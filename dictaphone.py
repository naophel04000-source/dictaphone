import time

device_name = "SmartDictaphone"
is_recording = False
is_running = True
recording_count = 0
recordings = []


def start_recording(recordings_list, current_count):
    try:
        raw_duration = input("Enter duration in seconds: ")
        duration = int(raw_duration)

        if duration <= 0:
            print("Duration must be greater than 0.")
            return current_count
        else:
            new_count = current_count + 1
            file_name = f"recording_{new_count}.wav"
            recordings_list.append(file_name)

            print("Status: recording is ON.")
            print("Recording", file_name, "for", duration, "second(s)...")

            time.sleep(duration)

            print("Status: recording is OFF. Saved:", file_name)
            return new_count
    except ValueError:
        print("Invalid input. Please enter a whole number.")
        return current_count


def list_recordings(recordings_list):
    print("\n--- Saved recordings ---")
    if len(recordings_list) == 0:
        print("No recordings yet.")
    else:
        for index, item in enumerate(recordings_list, start=1):
            print(f"{index}. {item}")


def delete_recording(recordings_list):
    if len(recordings_list) == 0:
        print("No recordings to delete.")
        return

    list_recordings(recordings_list)

    try:
        raw_choice = input("Enter the number of the recording to delete: ")
        choice_index = int(raw_choice)

        if 1 <= choice_index <= len(recordings_list):
            removed_file = recordings_list.pop(choice_index - 1)
            print("Deleted:", removed_file)
        else:
            print("Number out of range.")
    except ValueError:
        print("Invalid input. Please enter a number.")


print("Welcome to", device_name)

while is_running:
    print("\n--- Menu ---")
    print("1. Start recording")
    print("2. Stop recording")
    print("3. Exit")
    print("4. List recordings")
    print("5. Delete a recording")

    user_choice = input("Choose an action (1, 2, 3, 4 or 5): ")

    if user_choice == "1":
        is_recording = True
        recording_count = start_recording(recordings, recording_count)
        is_recording = False
    elif user_choice == "2":
        if is_recording:
            is_recording = False
            print("Status: recording stopped manually.")
        else:
            print("Status: no recording is currently active.")
    elif user_choice == "3":
        is_running = False
        print("Shutting down", device_name + ". Goodbye!")
    elif user_choice == "4":
        list_recordings(recordings)
    elif user_choice == "5":
        delete_recording(recordings)
    else:
        print("Invalid choice. Please select a valid option.")

    if is_running:
        time.sleep(1)
