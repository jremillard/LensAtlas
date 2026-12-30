"""Projection zoom lens with an image inside, 19 elements, 4.5 to 4.53 mm, f/2.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27  # not given in the patent
EPD = 0.22  # no value depends on it

POSITIONS = {  # d12, d14, d16
    1: (1.326, 13.775, 23.863),
    2: (1.366, 13.551, 24.047),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-1.380143341, 0.007112400844, -0.0004366604776, -2.646669163e-06, 1.507464925e-06, -4.405474393e-08, -1.992821613e-09, 1.185829986e-10, 7.17424077e-13, -1.459713579e-13, 1.050120155e-15, 1.000435274e-16, -1.429164205e-18, -3.918625686e-20, 7.48133578e-22, 8.196066817e-24, -1.881861998e-25, -7.089378466e-28, 1.8813995e-29),
    2: (-5.160402703, 0.007188934392, -0.0005192323468, 6.392872619e-06, -5.829837249e-07, 1.84062574e-07, -9.892154236e-09, -1.142219181e-10, 2.17520062e-11, -2.414942321e-13, -2.139295099e-14, 4.297113144e-16, 1.388086077e-17, -4.254078796e-19, -1.608219379e-21, 9.534378141e-23, 1.417819382e-24, -4.532233316e-26, 2.505015332e-28),
    3: (-0.016091508, -0.0007535280144, -1.424177435e-05, 3.900378831e-06, 2.089845379e-08, -8.486141937e-09, -1.891225711e-11, 1.018971635e-11, 1.010838134e-14, -7.380197047e-15, -2.226616193e-18, 3.296325427e-18, -4.869684725e-22, -8.859463781e-22, 3.982138319e-25, 1.310965954e-25, -8.463878978e-29, -8.192194049e-30, 6.245359343e-33),
    4: (0.416516624, -0.001812429684, 0.0002265257895, 2.220534795e-06, -1.004943708e-06, 1.521219978e-08, 2.637785222e-09, -5.50896164e-11, -4.240552471e-12, 8.275646245e-14, 4.29550761e-15, -6.815867569e-17, -2.748827692e-18, 3.201580804e-20, 1.076968563e-21, -8.044355827e-24, -2.356455479e-25, 8.392120484e-28, 2.204439623e-29),
}  # fmt: skip


def rows(d12, d14, d16):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (-9.9226, 2.561, 1.53158),  # 1
        (-23.3251, 5.68, None),
        (32.9998, 2.442, 1.53158),
        (55.5286, 3.403, None),
        (26.6887, 1.134, 1.90525),  # 5
        (13.7016, 5.627, None),
        (21.9306, 1.514, 1.90366),
        (11.614, 7.487, None),
        (-34.6213, 2.941, 1.80518),
        (-28.6761, 0.534, None),  # 10
        (-25.5937, 1.772, 1.744),
        (23.3926, d12, None),
        (63.7235, 7.229, 1.6727),
        (-32.3355, d14, None),
        (43.6151, 8.509, 1.717),  # 15
        (-42.4737, d16, None),
        (93.5718, 7.933, 1.62299),
        (-15.4036, 2.797, 1.80518),
        (21.9832, 4.977, 1.497),
        (-28.9068, 3.574, None),  # 20
        (63.3463, 4.438, 1.7725),
        (-89.5368, 47.341, None),
        (45.4377, 6.807, 1.6779),
        (-151.734, 50.267, None),
        (291.1131, 5.004, 1.51633),  # 25
        (-19.2917, 1.37, 1.72047),
        (-39.9355, 32.502, None),
        (-50.0452, 5.523, 1.85026),
        (38.1667, 5.526, 1.497),
        (-41.5666, 0.476, None),  # 30
        (49.7582, 7.658, 1.497),
        (-55.2522, 0.15, None),
        (63.0602, 3.587, 1.89286),
        (6283.766, 12.76, None),
        (0.0, 49.915, 1.51633),  # 35
        (0.0, 0.0, None),  # 36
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
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
print(json.dumps(out))
