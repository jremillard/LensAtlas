"""Copying lens, 12 elements, 100 to 161.898 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d13, d19, d25
    1: (17.93378, 1.088785, 1.088785, 17.93378, 486.9035),
    2: (10.67783, 8.344735, 8.344735, 10.67783, 440.408),
    3: (3.42188, 15.600685, 15.600685, 3.42188, 289.644),
    4: (10.67783, 8.344735, 8.344735, 10.67783, 138.8804),
    5: (17.93378, 1.088785, 1.088785, 17.93378, 92.3842),
}


def rows(d6, d12, d13, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (45.35861, 2.10601, 1.6236),  # 1
        (68.40033, 5.75499, None),
        (-55.76736, 0.99857, 1.55957),
        (35.21118, 1.30032, None),
        (38.29087, 3.64275, 1.53269),  # 5
        (316.18198, d6, None),
        (0.0, 2.59752, 1.69346),
        (-52.4948, 0.02489, None),
        (-556.98922, 0.76526, 1.66691),
        (55.4034, 0.90213, None),  # 10
        (62.87554, 1.80738, 1.66986),
        (0.0, d12, None),
        (0.0, d13, None),
        (0.0, 1.80738, 1.66986),
        (-62.87554, 0.90213, None),  # 15
        (-55.4034, 0.76526, 1.66691),
        (556.98922, 0.02489, None),
        (52.4948, 2.59752, 1.69346),
        (0.0, d19, None),
        (-316.18198, 3.64275, 1.53269),  # 20
        (-38.29087, 1.30032, None),
        (-35.21118, 0.99857, 1.55957),
        (55.76736, 5.75499, None),
        (-68.40033, 2.10601, 1.6236),
        (-45.35861, d25, None),  # 25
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
