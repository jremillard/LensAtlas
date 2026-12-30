"""Projection zoom lens, 24 to 31 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d10, d16, d25, d30
    1: (3.0825, 11.6199, 2.213, 1.27, 12.96),
    2: (2.939, 0.4289, 6.4804, 9.299, 12.103),
}


def rows(d8, d10, d16, d25, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (54.648, 6.5, 1.8042),  # 1
        (188.068, 0.2, None),
        (41.959, 1.6, 1.7725),
        (23.133, 7.7, None),
        (316.256, 1.5, 1.60311),  # 5
        (25.598, 10.0, None),
        (-42.359, 1.4, 1.497),
        (91.398, d8, None),
        (224.823, 5.0, 1.835),
        (-80.326, d10, None),  # 10
        (43.25, 8.4, 1.64769),
        (-32.362, 1.0, 1.80518),
        (-81.239, 18.4, None),
        (49.32, 5.0, 1.4565),
        (-24.951, 1.0, 1.58913),  # 15
        (-39.851, d16, None),
        (-116.231, 2.0, 1.71736),
        (43.783, 5.1, None),
        (-18.518, 1.0, 1.7552),
        (54.935, 8.1, 1.62),  # 20
        (-25.371, 0.2, None),
        (-175.768, 5.4, 1.7725),
        (-51.972, 0.2, None),
        (74.777, 4.4, 1.60311),
        (0.0, d25, None),  # 25
        (45.039, 5.5, 1.78472),
        (272.468, 0.8, None),
        (0.0, 25.0, 1.58913),
        (0.0, 3.0, 1.5168),
        (0.0, d30, None),  # 30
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
print(json.dumps(out))
