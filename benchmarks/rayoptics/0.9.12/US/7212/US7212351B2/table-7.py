"""Zoom lens, 5 elements, 6.464 to 18.42 mm, f/3.33 to 5.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d8, d10
    1: (11.236, 5.859, 2.143),
    2: (4.782, 5.907, 4.576),
    3: (0.225, 5.871, 9.755),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.00041673, -4.5309e-05, 2.0852e-06, -1.952e-07),
    6: (0.0, -0.00078656, -9.4142e-05, 1.0613e-05, -3e-07),
    9: (-0.9738, -0.0042198, -0.00015162, -6.3744e-05, 5.736e-06),
}  # fmt: skip


def rows(d4, d8, d10):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-1509.343, 1.0, 1.8061),  # 1
        (4.505, 0.814, None),
        (6.136, 1.9, 1.7552),
        (23.672, d4, None),
        (0.0, 0.0, None),  # 5
        (5.02, 2.3, 1.497),
        (-4.305, 0.7, 1.90366),
        (-6.592, d8, None),
        (-3.141, 1.0, 1.6935),
        (-4.676, d10, None),  # 10
        (0.0, 0.86, 1.53996),
        (0.0, 0.27, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.68, None),  # 14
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
print(json.dumps(out))
