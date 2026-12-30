"""Zoom lens, 7 elements, 8.1 to 15.6 mm, f/3.62 to 5.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.41  # no value depends on it

POSITIONS = {  # d4, d10, d14, d18
    1: (6.6, 2.492, 0.2, 0.425395),
    2: (4.449, 1.411, 3.432, 0.426369),
    3: (1.913, 0.999, 6.379, 0.427602),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    8: (0.0, 0.0, 0.0044482, 0.0, 0.0014294, 0.0, -0.00010774, 0.0, -1.3632e-05, 0.0, 0.0),
    9: (0.0, 0.0, 0.0093351, 0.0, 0.0017133, 0.0, 0.00017999, 0.0, 1.0903e-05, 0.0, 0.0),
    11: (0.0, 0.0007026, 0.0011883, 0.0015588, 4.4261e-05, -7.8636e-05, 0.0001403, -6.6205e-05, 1.1538e-05, 1.0503e-07, 1.2478e-06),
    12: (0.0, 0.0, 0.0025075, 0.00022412, 0.00014899, 6.838e-06, 2.4088e-05, -4.0559e-05, 2.1298e-05, -5.0301e-06, 1.5328e-10),
    18: (0.0, 0.0, 1.9302e-06, 0.0, -1.6768e-08, 0.0, -9.6374e-11, 0.0, -3.2959e-13, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-276.988, 0.8, 1.801),  # 1
        (8.261, 1.1, None),
        (8.148, 2.0, 1.834),
        (13.054, d4, None),
        (0.0, 0.2, None),  # 5
        (2.702, 1.9, 1.48749),
        (-11.331, 0.16, None),
        (-5.21, 0.797, 1.84666),
        (-10.54, 0.398, None),
        (0.0, d10, None),  # 10
        (-6.671, 0.64, 1.5834),
        (-6.805, 1.5, None),
        (-2.938, 0.3, 1.51823),
        (-7.065, d14, None),
        (0.0, 1.5, 1.5168),  # 15
        (0.0, 0.2, None),
        (0.0, 2.0, 1.6405),
        (-7.143, d18, None),  # 18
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
