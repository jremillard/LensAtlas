"""Telephoto lens, 8 elements, 291.01 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d12, d14
    1: (11.28, 74.74, 53.918978),
    2: (12.3, 73.72, 53.919008),
    3: (25.07, 60.95, 53.909388),
}


def rows(d9, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (161.225, 8.31, 1.48749),  # 1
        (-1623.208, 0.5, None),
        (74.138, 12.0, 1.43875),
        (2644.674, 2.71, None),
        (0.0, 3.5, 1.80651),  # 5
        (220.986, 42.49, None),
        (56.983, 2.5, 1.74851),
        (31.982, 9.24, 1.497),
        (515.563, d9, None),
        (-428.107, 5.98, 1.82952),  # 10
        (-75.095, 2.57, 1.578),
        (35.98, d12, None),
        (-80.226, 5.39, 1.62586),
        (-55.206, d14, None),  # 14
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
