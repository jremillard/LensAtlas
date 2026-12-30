"""Projection zoom lens, 11 elements, 4.8 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.24  # no value depends on it

POSITIONS = {  # d20
    1: (3.06,),
    2: (3.02,),
    3: (3.11,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.594e-05, -7.2383e-08, 8.1385e-11, -2.5007e-14),
    2: (0.0, 4.0982e-05, -6.7036e-08, 0.0, 0.0),
    7: (0.0, 0.00069832, -3.7298e-06, 1.7747e-08, 2.4069e-11),
    8: (-1.0, 0.00056804, -2.5136e-06, 0.0, 0.0),
    14: (-1.0, -0.00011046, -2.0475e-07, -7.4015e-09, 0.0),
    15: (-0.4837, 4.8531e-05, -2.5217e-07, -3.798e-09, -4.3644e-11),
}  # fmt: skip


def rows(d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (108.133, 2.4, 1.53116),  # 1
        (23.876, 9.22, None),
        (26.329, 1.8, 1.8515),
        (14.216, 4.31, None),
        (23.868, 1.5, 1.84666),  # 5
        (10.312, 10.07, None),
        (-11.714, 2.0, 1.53116),
        (-22.47, 1.0, None),
        (22.338, 6.55, 1.68893),
        (-16.512, 1.5, 1.83481),  # 10
        (8.32, 8.99, 1.72825),
        (-20.157, 0.1, None),
        (0.0, 6.66, None),
        (-58.391, 4.0, 1.58913),
        (-10.171, 0.2, None),  # 15
        (-19.302, 1.3, 1.84666),
        (18.297, 7.2, 1.497),
        (-16.46, 0.2, None),
        (65.556, 8.0, 1.48749),
        (-17.084, d20, None),  # 20
        (0.0, 17.0, 1.51633),
        (0.0, 2.99, None),  # 22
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
