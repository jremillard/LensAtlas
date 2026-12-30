"""Projection zoom lens, 16 elements, 1 to 2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d10, d13, d25, d31
    1: (0.726, 2.553, 0.384, 0.021, -0.004785848),
    2: (0.392, 1.107, 1.224, 0.96, -0.01403538),
    3: (0.389, 0.035, 1.536, 1.723, -0.02441589),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (0.242, -0.0179508, 0.407493, -0.216432, -0.0487376, 0.0629978, 0.010908, -0.0128056, -0.00500715, 0.0035817, 0.000576956),
    2: (0.2926, -0.0145259, 0.366187, -0.205799, -0.00328608, 0.00660294, 0.00148786, 0.00168364, 0.00452616, 0.00483603, -0.00416043),
    16: (0.0, 0.0, -0.242752, 0.0, -0.211133, 0.0, -0.707746, 0.0, 1.00116, 0.0, 0.0),
    17: (0.0, 0.0, -0.114153, 0.0, -0.0863096, 0.0, -0.429166, 0.0, 0.452795, 0.0, 0.0),
    26: (0.0, 0.0, -0.100809, -0.00207625, 0.0523353, 2.09609e-05, -0.0138391, 0.00336511, -0.000922151, 0.0, 0.0),
    27: (0.0, 0.0, -0.0933934, 0.00527378, 0.0408235, 0.0113204, -0.00936726, -0.0163296, 0.00961718, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d10, d13, d25, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (-2.438, 0.228, 1.491),  # 1
        (-2.621, 0.073, None),
        (-32.372, 0.088, 1.5891),
        (1.304, 0.47, None),
        (-3.963, 0.078, 1.618),  # 5
        (3.286, d6, None),
        (17.884, 0.203, 1.5814),
        (-4.366, 0.009, None),
        (3.24, 0.182, 1.7283),
        (17.727, d10, None),  # 10
        (2.992, 0.265, 1.6103),
        (-2.017, 0.058, 1.8052),
        (-3.947, d13, None),
        (-2.111, 0.052, 1.804),
        (112.724, 0.116, None),  # 15
        (-1.632, 0.217, 1.5686),
        (-1.064, 0.009, None),
        (-33.274, 0.059, 1.804),
        (1.588, 0.333, 1.497),
        (-1.381, 0.035, None),  # 20
        (-1.14, 0.07, 1.834),
        (3.319, 0.341, 1.497),
        (-1.799, 0.009, None),
        (7.47, 0.468, 1.497),
        (-1.41, d25, None),  # 25
        (-5.293, 0.164, 1.491),
        (67.625, 0.009, None),
        (166.69, 0.213, 1.8052),
        (-3.508, 1.978, None),
        (0.0, 1.692, 1.5163),  # 30
        (0.0, d31, None),  # 31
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
