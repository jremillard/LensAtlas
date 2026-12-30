"""Zoom lens, 16 elements, 70 to 140 mm, f/4.64 to 5.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d18, d30
    1: (2.5929, 32.1834, 55.137403),
    2: (15.28, 15.234, 59.399756),
    3: (18.7705, 2.826, 68.317321),
}


def rows(d13, d18, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (82.6447, 2.0, 1.77279),  # 1
        (36.9605, 8.6887, None),
        (-138.6274, 1.8, 1.64),
        (151.8914, 2.6551, None),
        (61.5613, 4.7043, 1.80458),  # 5
        (167.3722, 2.0, None),
        (74.581, 5.23, 1.64),
        (-422.1466, 0.1, None),
        (65.5006, 1.8, 1.78472),
        (29.2835, 7.6202, 1.64),  # 10
        (195.1004, 0.2, None),
        (59.953, 3.5978, 1.48749),
        (143.2392, d13, None),
        (537.9466, 1.4, 1.80454),
        (18.8956, 6.8087, 1.80458),  # 15
        (242.2438, 4.2297, None),
        (-81.0401, 1.4, 1.80384),
        (64.1056, d18, None),
        (0.0, 1.0, None),
        (38.3674, 3.9686, 1.77279),  # 20
        (-155.0001, 2.2159, None),
        (51.6311, 4.7267, 1.5168),
        (-30.1463, 1.4, 1.79504),
        (22.2304, 0.1172, None),
        (21.8052, 4.9612, 1.48749),  # 25
        (-135.3967, 5.0107, None),
        (48.0149, 4.723, 1.86074),
        (-47.6948, 4.2264, None),
        (-32.3971, 1.4, 1.80411),
        (37.9077, d30, None),  # 30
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
