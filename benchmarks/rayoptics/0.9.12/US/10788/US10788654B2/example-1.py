"""Projection zoom lens with an image inside, 23 elements, 1 to 1.8 mm, f/2 to 2.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 34
EPD = 0.05  # no value depends on it

POSITIONS = {  # d20, d28, d30, d38, d41
    1: (3.37, 9.13, 0.11, 2.93, 1.36),
    2: (3.28, 4.31, 2.21, 1.74, 5.36),
    3: (3.88, 1.25, 2.92, 0.11, 8.73),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-0.863105946, -0.00848838562032, 0.0358229624368, -0.009326019605606, -0.0007016597535287, 0.0006964900036099, -5.874094212214e-05, -2.405710895732e-05, 4.765944077027e-06, 2.868353689495e-07, -1.436567001258e-07, 4.63031883365e-09, 2.099124645986e-09, -1.843107609121e-10, -1.263292218293e-11, 2.101827885865e-12, -1.258973565408e-14, -8.457471044504e-15, 3.302329024991e-16),
    2: (-0.68995325, -0.003143703130843, 0.02075819200828, -0.001074561605664, -0.002265299557429, 0.0004382752692656, 6.896939929412e-05, -2.227780250099e-05, -1.466752831877e-06, 7.560550132294e-07, 4.660757172061e-09, -1.502980442253e-08, 2.604720237471e-10, 2.058924022206e-10, -8.041901173895e-12, -1.551465998823e-12, 8.071496668553e-14, 5.73545234023e-15, -3.661023978258e-16),
    17: (0.0, 0.0005853883428599, 0.00139254258139, 0.001033342238282, 0.0002294838764873, -0.0005070209985669, 1.754797954593e-05, 0.0001284758570969, -2.606155130656e-05, -1.357460347157e-05, 3.779862991883e-06, 9.034160226186e-07, -2.926271292839e-07, -3.917726629409e-08, 1.362728190195e-08, 1.004053293376e-09, -3.581384042498e-10, -1.124465182314e-11, 4.027908776429e-12),
    18: (0.0, 0.001600701924905, -0.0006271158107739, 0.007375444379015, -0.005305197362912, 0.001392069370243, 0.00074017524668, -0.0006975680042824, 0.0001093880102665, 8.898194943887e-05, -3.946780471087e-05, -1.240134031402e-06, 3.751189331531e-06, -5.175591468741e-07, -1.288370093228e-07, 3.629813154912e-08, -2.956653551875e-11, -7.251540709593e-10, 5.851265644449e-11),
}  # fmt: skip


def rows(d20, d28, d30, d38, d41):
    """Surfaces 1 to 47: radius (0 is flat), thickness, index."""
    return [
        (-3.4642, 0.9174, 1.53158),  # 1
        (-5.7566, 0.846, None),
        (15.3838, 0.2994, 1.804),
        (3.9734, 2.1694, None),
        (-54.5104, 0.2994, 1.62299),  # 5
        (4.9057, 1.1604, None),
        (-23.414, 2.2177, 1.80518),
        (-9.0295, 6.6827, None),
        (-23.3515, 0.9652, 1.80809),
        (-7.8383, 0.1183, None),  # 10
        (13.5687, 2.5313, 1.43875),
        (-5.9854, 0.2462, 1.59551),
        (-10.3377, 0.2559, None),
        (35.436, 0.2439, 1.84666),
        (5.1777, 2.8697, 1.497),  # 15
        (-10.0775, 0.8014, None),
        (-5.931, 0.851, 1.51007),
        (-4.5631, 11.0893, None),
        (8.5158, 3.482, 1.804),
        (14.9897, d20, None),  # 20
        (-12.4621, 0.3549, 1.56732),
        (10.8963, 2.0673, None),
        (-20.3042, 2.1414, 1.6668),
        (-7.3929, 0.0444, None),
        (7.8537, 2.8139, 1.79952),  # 25
        (66.4386, 0.3797, None),
        (-97.7027, 0.3327, 1.60311),
        (7.2803, d28, None),
        (27.3374, 0.6463, 1.788),
        (-29.3044, d30, None),  # 30
        (5.535, 1.1604, 1.804),
        (-13.4472, 0.2241, 1.6398),
        (4.0001, 2.1443, None),
        (0.0, 0.6653, None),
        (-3.7727, 0.2218, 1.85478),  # 35
        (-34.0039, 0.0444, None),
        (-2602.2407, 0.9682, 1.497),
        (-4.2205, d38, None),
        (14.3371, 1.7539, 1.43875),
        (-5.1856, 0.2664, 1.7859),  # 40
        (-7.6376, d41, None),
        (12.2267, 1.8455, 1.89286),
        (-112.8596, 2.2179, None),
        (0.0, 5.5447, 1.51633),
        (0.0, 0.1109, None),  # 45
        (0.0, 0.6654, 1.48749),
        (0.0, 0.0319, None),  # 47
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
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
print(json.dumps(out))
