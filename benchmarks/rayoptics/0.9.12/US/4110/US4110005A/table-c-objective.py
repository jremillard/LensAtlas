"""Zoom lens, 14 elements, 0.299 to 2.219 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.015  # no value depends on it

POSITIONS = {  # d7, d12, d14, d26
    1: (0.029, 1.198, 0.016, 0.550351),
    2: (0.821, 0.249, 0.172, 0.5505156),
    3: (1.112, 0.114, 0.016, 0.5523784),
}


def rows(d7, d12, d14, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (5.279, 0.084, 1.805),  # 1
        (1.67, 0.276, 1.62),
        (0.0, 0.004, None),
        (2.339, 0.1, 1.658),
        (4.191, 0.004, None),  # 5
        (1.583, 0.221, 1.658),
        (7.391, d7, None),
        (5.201, 0.038, 1.691),
        (0.459, 0.153, None),
        (-0.877, 0.038, 1.669),  # 10
        (0.639, 0.113, 1.805),
        (7.187, d12, None),
        (-0.576, 0.042, 1.624),
        (-1.459, d14, None),
        (1.055, 0.102, 1.689),  # 15
        (-1.682, 0.038, None),
        (0.0, 0.209, 1.517),
        (0.0, 0.138, None),
        (1.785, 0.088, 1.62),
        (-1.785, 0.004, None),  # 20
        (0.614, 0.109, 1.717),
        (15.718, 0.031, None),
        (-0.826, 0.251, 1.785),
        (0.468, 0.107, None),
        (0.967, 0.163, 1.72),  # 25
        (-0.618, d26, None),  # 26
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
