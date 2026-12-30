"""Zoom lens, 6 elements, 6.84 to 19.34 mm, f/3.1 to 5.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.34  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (14.67, 4.39, 5.54, -0.001264),
    2: (6.42, 9.87, 4.55, 0.014299),
    3: (1.18, 17.4, 3.96, 0.020853),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    3: (-0.1203895, -0.00084272221, 0.001663646, -0.0012361451, 0.00049995601, -8.4437325e-05, -1.5335565e-07, 9.2552379e-07, 1.4639216e-07, -1.5183261e-08, -2.4340824e-09, -7.807121e-12, -1.6427577e-12),
    4: (-1.0136145, -0.0013852223, 0.002325889, -0.0022180528, 0.0010189926, -0.00024297693, 1.8994798e-05, 2.1106089e-06, -1.378388e-07, -5.9916673e-08, 4.0648415e-09, 6.9331766e-11, 1.0051424e-11),
    9: (-1.0113311, -0.0026835406, 0.0019301562, -0.0012220252, -9.1894272e-05, -1.2324106e-05, -9.3557688e-08, -5.2108175e-09, -2.7919542e-11, -1.2530334e-12, -9.1359365e-15, 0.0, 0.0),
    10: (3.1747806, -0.0024301499, 0.0031374254, -0.0013514997, -2.8295996e-05, -1.9371384e-06, -7.0336493e-09, -1.3662537e-10, 1.245968e-12, -3.825542e-16, 2.3902578e-15, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (190.6406, 0.6, 1.72916),  # 1
        (6.4768, 2.3, None),
        (17.138, 1.8, 1.60595),
        (-468.955, d4, None),
        (0.0, 0.75, None),  # 5
        (5.5925, 3.52, 1.755),
        (-6.9178, 0.66, 1.6727),
        (6.179, 0.2, None),
        (5.8102, 0.95, 1.50957),
        (6.7488, d10, None),  # 10
        (59.7154, 1.66, 1.50957),
        (-20.1377, d12, None),
        (0.0, 0.8, 1.5168),
        (0.0, d14, None),  # 14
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
