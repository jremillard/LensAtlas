"""Zoom lens, 18 elements, 72.01 to 195 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d14, d20, d24, d27, d31, d33
    1: (2.0, 22.209, 19.979, 8.931, 2.155, 4.073, 17.106, 35.348),
    2: (22.798, 6.752, 9.878, 3.262, 10.23, 11.769, 11.18, 41.26),
    3: (35.0, 2.0, 2.1, 3.46, 12.617, 16.961, 2.0, 50.363),
}


def rows(d5, d12, d14, d20, d24, d27, d31, d33):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (79.0842, 5.95, 1.4875),  # 1
        (264.5438, 0.1, None),
        (76.9959, 1.0, 1.62),
        (48.0525, 8.95, 1.497),
        (237.001, d5, None),  # 5
        (212.5326, 1.0, 1.9537),
        (35.1692, 2.15, None),
        (52.5161, 1.0, 1.5935),
        (25.5276, 6.4, 1.963),
        (56.3526, 4.91, None),  # 10
        (-81.6868, 1.0, 1.755),
        (117.0223, d12, None),
        (229.9072, 3.32, 2.0007),
        (-149.7696, d14, None),
        (108.7396, 4.23, 1.5186),  # 15
        (-81.0701, 0.1, None),
        (44.1054, 6.79, 1.4971),
        (-43.2444, 1.0, 1.9229),
        (208.7919, 6.96, None),
        (0.0, d20, None),  # 20
        (-123.9327, 2.46, 2.0027),
        (-59.8965, 0.1, None),
        (76.0756, 2.78, 1.4971),
        (-9120.5459, d24, None),
        (-400.9124, 3.38, 1.7847),  # 25
        (-35.1385, 1.0, 1.744),
        (31.1285, d27, None),
        (86.5286, 1.0, 1.8513),
        (46.8866, 3.27, None),
        (51.7194, 5.85, 1.6976),  # 30
        (-51.0112, d31, None),
        (-83.2716, 1.0, 1.7296),
        (200.0, d33, None),
        (0.0, 1.6, 1.5168),
        (0.0, 1.0, None),  # 35
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
