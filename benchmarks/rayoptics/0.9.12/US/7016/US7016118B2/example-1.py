"""Zoom projection lens, 30.8 to 36.9 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d13, d15, d20
    1: (7.41, 8.9, 0.7, 7.58, 0.65),
    2: (1.22, 7.26, 4.66, 6.74, 5.37),
}


def rows(d6, d11, d13, d15, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (48.958, 1.8, 1.524),  # 1
        (20.0, 8.58, None),
        (-84.682, 1.55, 1.518),
        (35.33, 1.28, None),
        (34.049, 3.3, 1.839),  # 5
        (70.917, d6, None),
        (52.275, 5.08, 1.839),
        (-123.814, 0.15, None),
        (46.987, 6.62, 1.839),
        (-34.604, 1.35, 1.854),  # 10
        (142.365, d11, None),
        (414.262, 2.61, 1.489),
        (-67.74, d13, None),
        (43.584, 1.0, 1.625),
        (21.111, d15, None),  # 15
        (-13.764, 1.45, 1.854),
        (69.046, 8.0, 1.605),
        (-20.352, 0.15, None),
        (746.047, 6.03, 1.699),
        (-37.707, d20, None),  # 20
        (82.906, 6.06, 1.812),
        (-94.973, 5.0, None),
        (0.0, 30.03, 1.518),
        (0.0, 2.862857, None),  # 24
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
print(json.dumps(out))
