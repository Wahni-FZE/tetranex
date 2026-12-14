def set_quotation_tracking_no(doc, method=None):
    # name is already set when validate runs, also for duplicates and amendments
    doc.tracking_no = doc.name
