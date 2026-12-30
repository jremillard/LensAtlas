"""Zoom lens, 8 elements, 1 to 2.78 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d9, d11, d15
    1: (4.01, 0.19, 1.25, 0.9442874),
    2: (2.62, 0.09, 2.74, 0.9598295),
    3: (1.54, 0.19, 3.72, 1.009935),
}


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-41.35, 0.12, 1.785),  # 1
        (-4.17, 0.01, None),
        (-5.88, 0.09, 1.658),
        (1.47, d4, None),
        (2.09, 0.11, 1.697),  # 5
        (0.0, 0.01, None),
        (1.24, 0.16, 1.697),
        (-4.08, 0.05, 1.785),
        (4.08, d9, None),
        (1.56, 0.05, 1.518),  # 10
        (0.71, d11, None),
        (3.32, 0.22, 1.697),
        (-1.64, 0.06, None),
        (-1.43, 0.09, 1.785),
        (-3.65, d15, None),  # 15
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
