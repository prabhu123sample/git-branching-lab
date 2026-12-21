FEATURE_NOTIFICATION_ENABLED = False


def send_notification(customer_name):

    if FEATURE_NOTIFICATION_ENABLED:

        print("Notification sent successfully")

        print("Customer:", customer_name)

    else:

        print("Notification feature is disabled")


send_notification("Customer1001")