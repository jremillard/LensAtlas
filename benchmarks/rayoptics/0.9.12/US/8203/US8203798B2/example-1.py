"""Endoscope objective with focusing, 8 elements, 1.28 mm, f/6.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 8
EPD = 0.064  # no value depends on it

POSITIONS = {  # d8, d10
    1: (1.42, 0.23),
    2: (1.17, 0.48),
}


def rows(d8, d10):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.32, 1.88814),  # 1
        (1.115, 1.59, None),
        (-26.666, 1.21, 1.77621),
        (-2.065, 0.02, None),
        (1.662, 0.28, 1.77621),  # 5
        (1.83, 0.36, 1.93429),
        (1.239, 0.18, None),
        (0.0, d8, None),
        (0.0, 1.06, 1.48915),
        (-1.735, d10, None),  # 10
        (-1.97, 0.36, 1.58482),
        (-2.281, 0.07, None),
        (4.155, 1.1, 1.48915),
        (-2.021, 0.32, 1.93429),
        (-4.362, 0.23, None),  # 15
        (0.0, 0.3, 1.52498),
        (0.0, 0.51, None),
        (0.0, 0.75, 1.51825),
        (0.0, 0.49, 1.50801),  # 19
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
