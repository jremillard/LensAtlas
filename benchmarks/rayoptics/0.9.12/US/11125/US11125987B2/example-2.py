"""Projection zoom lens with an image inside, 21 elements, 1 to 1.1 mm, f/2 to 2.11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 32
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d10, d12, d24, d26, d29, d31, d37
    1: (0.5658, 6.5764, 1.959, 2.3768, 3.1126, 0.2468, 2.9317, 0.8773),
    2: (0.5658, 6.5764, 1.959, 0.9137, 3.3231, 0.6277, 2.1693, 2.5114),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-1.62700196, 0.0567804728, -0.00504642157, -0.00223881633, 0.000587591418, -4.12249386e-06, -1.58491045e-05, 1.52970864e-06, 1.87406558e-07, -3.55835351e-08, -5.57100203e-10, 3.92085012e-10, -9.11556265e-12, -2.3462237e-12, 1.03472771e-13, 7.37825726e-15, -4.24147535e-16, -9.61468443e-18, 6.43334072e-19),
    2: (-3.13211584, 0.0621093044, -0.0176089035, 0.00616920637, -0.00182356441, 0.000318738133, -2.61780227e-05, -1.39706368e-06, 6.65853936e-07, -7.65007833e-08, 1.89984498e-09, 5.26834997e-10, -5.03917443e-11, -4.49432404e-12, 1.36988053e-12, -1.34703395e-13, 7.06952824e-15, -2.06744561e-16, 2.84180934e-18),
    19: (-3.5970447, 0.0, 0.00415755558, -0.00251963604, -0.000646207476, 0.00344586559, -0.00267747385, 0.000781388077, 2.5501328e-05, -7.11029051e-05, 1.49674189e-05, -4.13219054e-07, -2.476599e-07, 9.04754734e-08, -2.84254672e-08, 2.91295103e-09, 5.46345472e-10, -1.40321283e-10, 8.36137214e-12),
    20: (-0.003587764, 0.0, 0.00365203161, -0.000817955595, 0.000727651692, -8.69762905e-05, 5.07174556e-05, -0.000153884028, 5.15177621e-05, 2.12581973e-05, -1.42104694e-05, 9.40667835e-07, 8.8094234e-07, -1.74806182e-07, -1.42214884e-08, 6.32457358e-09, -2.24931113e-10, -6.82415658e-11, 5.452654e-12),
    23: (-8.991e-06, 0.0, 0.00211388542, -0.000131472336, -8.03100538e-06, 2.13490163e-05, -7.07700246e-06, -7.78323998e-07, 5.99014366e-07, -5.27311963e-09, -2.19836295e-08, 6.72687263e-10, 3.82397045e-10, -8.4254867e-12, -2.52579693e-12, 0.0, 0.0, 0.0, 0.0),
    24: (-0.004305345, 0.0, 0.00152197992, -0.000110102245, 1.34203547e-05, 1.53516052e-05, -7.05676099e-06, -5.55108426e-08, 4.56263683e-07, -3.10521565e-08, -1.35683877e-08, 9.99286496e-10, 2.01470419e-10, -9.29157227e-12, -1.20266577e-12, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d10, d12, d24, d26, d29, d31, d37):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (-2.9527, 1.1116, 1.53158),  # 1
        (-5.8094, 1.9931, None),
        (14.6679, 0.494, 1.8919),
        (4.4823, 1.3174, None),
        (8.2634, 0.2717, 1.83481),  # 5
        (3.5207, 2.4712, None),
        (-5.6927, 1.4761, 1.65844),
        (14.6007, d8, None),
        (713.9718, 1.3649, 1.804),
        (-7.3678, d10, None),  # 10
        (-14.9774, 1.2439, 1.48749),
        (-6.7905, d12, None),
        (10.8912, 0.5643, 1.80518),
        (23.9103, 9.3866, None),
        (11.3413, 2.5823, 1.58913),  # 15
        (-7.2684, 0.2468, 1.84666),
        (6.3768, 3.4806, 1.497),
        (-8.2345, 0.2953, None),
        (-17.3522, 0.951, 1.51007),
        (-8.0176, 4.0976, None),  # 20
        (7.2581, 1.2068, 1.48749),
        (11.9252, 17.4724, None),
        (-6.8218, 1.1187, 1.51007),
        (-6.9482, d24, None),
        (24.0334, 2.2473, 1.804),  # 25
        (-25.1861, d26, None),
        (10.3251, 0.2468, 1.84666),
        (4.7371, 2.5917, 1.56732),
        (-12.7042, d29, None),
        (-17.3426, 0.8478, 1.84666),  # 30
        (-1448.4238, d31, None),
        (0.0, 3.7339, None),
        (-4.6604, 0.247, 1.804),
        (10.0437, 1.3452, 1.497),
        (-6.8875, 0.1578, None),  # 35
        (46.2191, 1.6984, 1.497),
        (-5.4051, d37, None),
        (15.4436, 1.0587, 1.84666),
        (-48.8026, 3.1125, None),
        (0.0, 6.1756, 1.5168),  # 40
        (0.0, 0.1376, None),  # 41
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
print(json.dumps(out))
