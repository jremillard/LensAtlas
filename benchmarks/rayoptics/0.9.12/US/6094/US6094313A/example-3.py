"""Zoom lens, 10 elements, 36.77 to 184.996 mm, f/3.2 to 11.16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d16, d20
    1: (0.52205, 3.3554, 19.6442, 9.284882),
    2: (1.60767, 3.3554, 18.67493, 10.891131),
    3: (17.66806, 2.5876, 7.79543, 40.934407),
    4: (21.94833, 2.2, 2.10922, 95.905079),
    5: (22.37488, 2.1701, 1.45, 108.702289),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -9.7995e-07, 4.94472e-09, 1.29021e-11, -2.69215e-13),
    4: (0.0, -8.59031e-07, -6.01175e-09, 1.45525e-11, 1.44589e-13),
    8: (0.0, 4.88254e-07, 2.44934e-07, -7.39528e-09, 8.92442e-11),
    11: (0.0, 5.3089e-05, 5.1436e-07, 1.58959e-09, 4.06351e-11),
    14: (0.0, 2.5336e-05, 8.46022e-08, -3.12384e-09, 2.32086e-11),
    19: (0.0, 2.5779e-05, 7.8006e-08, -1.5033e-10, 1.7915e-12),
}  # fmt: skip


def rows(d4, d8, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (30.67659, 4.0, 1.48749),  # 1
        (-218.83084, 0.77, None),
        (-85.57688, 1.7, 1.84666),
        (-194.50118, d4, None),
        (-41.82721, 1.2, 1.788),  # 5
        (15.33153, 1.05, None),
        (21.04459, 2.65, 1.84666),
        (-40.71156, d8, None),
        (0.0, 0.75, None),
        (-123.87517, 3.45, 1.497),  # 10
        (-11.00113, 0.1, None),
        (-12.93161, 1.2, 1.80349),
        (11.98236, 7.5, 1.6968),
        (1560.56224, 1.534, None),
        (104.00739, 3.5, 1.7),  # 15
        (-15.47475, d16, None),
        (-59.10758, 3.6, 1.80518),
        (-20.28826, 1.128, None),
        (-15.54446, 1.6, 1.7725),
        (55.52074, d20, None),  # 20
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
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
