"""Zoom lens, 10 elements, 5 to 15 mm, f/2.79 to 3.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d17, d21
    1: (12.36, 0.891, 1.201876),
    2: (4.146, 6.019, 1.204571),
    3: (0.8, 12.287, 1.208404),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.0014896, -7.7366e-05, 2.2258e-06),
    4: (0.0, 0.0010851, -7.2877e-05, 1.7235e-06),
    14: (0.0, 0.00049687, 0.00037785, -1.2728e-05),
    15: (0.0, 0.0036388, 0.00031081, 3.328e-06),
    17: (0.0, -0.00096914, 5.7013e-06, 3.2987e-06),
}  # fmt: skip


def rows(d6, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (13.015, 0.8, 1.85),  # 1
        (5.379, 3.0, None),
        (-16.773, 0.8, 1.522),
        (22.729, 0.8, None),
        (13.773, 1.5, 1.84666),  # 5
        (92.478, d6, None),
        (0.0, 0.6, None),
        (12.752, 2.183, 1.7545),
        (-40.474, 0.1, None),
        (5.681, 2.991, 1.651),  # 10
        (-64.723, 0.01, 1.514),
        (-64.723, 0.735, 1.84666),
        (6.146, 1.351, None),
        (-8.613, 1.5, 1.5834),
        (-5.19, 1.15, None),  # 15
        (-5.61, 1.0, 1.84666),
        (-11.463, d17, None),
        (14.286, 1.8, 1.7433),
        (-39.143, 0.729, None),
        (0.0, 2.0, 1.5168),  # 20
        (0.0, d21, None),  # 21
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
