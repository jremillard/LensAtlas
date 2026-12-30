"""Zoom lens, 8 elements, 1 to 2.78 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d9, d11, d15
    1: (3.49, 0.1, 1.28, 0.9409072),
    2: (2.27, 0.09, 2.51, 0.9426856),
    3: (1.31, 0.15, 3.42, 0.9186354),
}


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (38.2, 0.12, 1.785),  # 1
        (-3.95, 0.01, None),
        (-5.32, 0.09, 1.673),
        (1.23, d4, None),
        (1.8, 0.11, 1.697),  # 5
        (-8.2, 0.01, None),
        (1.02, 0.16, 1.697),
        (-2.65, 0.05, 1.785),
        (11.37, d9, None),
        (17.91, 0.05, 1.551),  # 10
        (0.63, d11, None),
        (3.63, 0.22, 1.697),
        (-1.73, 0.02, None),
        (-1.46, 0.09, 1.785),
        (-2.7, d15, None),  # 15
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
