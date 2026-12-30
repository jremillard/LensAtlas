"""Endoscope objective with focusing, 8 elements, 1.29 mm, f/6.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 9
EPD = 0.065  # no value depends on it

POSITIONS = {  # d9, d11
    1: (0.7, 0.35),
    2: (0.31, 0.74),
}


def rows(d9, d11):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.32, 1.88814),  # 1
        (1.035, 1.09, None),
        (-2.902, 1.37, 1.77621),
        (-2.667, 0.03, None),
        (3.461, 0.9, 1.74435),  # 5
        (-4.01, 0.09, None),
        (1.69, 0.31, 1.85504),
        (1.137, 0.08, None),
        (0.0, d9, None),
        (-3.617, 1.32, 1.48915),  # 10
        (-1.815, d11, None),
        (4.73, 0.32, 1.93429),
        (2.4, 1.63, 1.48915),
        (-1.919, 0.34, 1.70442),
        (-2.988, 0.15, None),  # 15
        (0.0, 0.3, 1.52498),
        (0.0, 0.51, None),
        (0.0, 0.75, 1.51825),
        (0.0, 0.5, 1.50801),  # 19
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
