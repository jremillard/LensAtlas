"""Projection zoom lens with an image inside, 20 elements, 3.44 to 3.61 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26  # not given in the patent
EPD = 0.17  # no value depends on it

POSITIONS = {  # d22, d25, d34, d38
    1: (7.56, 20.09, 1.01, 0.001365238),
    2: (4.23, 21.47, 2.95, 0.002439978),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-2.709620226, 0.003802116478, -6.920395872e-05, -1.887719355e-05, 1.215991325e-06, 9.562726472e-09, -3.070001121e-09, 5.331954285e-11, 3.637370404e-12, -1.245291817e-13, -1.955106927e-15, 1.242274587e-16, 5.122877813e-20, -6.580051362e-20, 4.62300695e-22, 1.806836733e-23, -2.076038239e-25, -2.025100454e-27, 2.942865285e-29),
    2: (-5.042577349, 0.00319768514, -0.0002667550481, 0.0002224189488, -5.665061931e-05, 8.111822492e-06, -8.25284042e-07, 6.532854521e-08, -3.999545095e-09, 1.779901747e-10, -5.345428147e-12, 1.028001394e-13, -1.4742078e-15, 2.754628597e-17, -3.585534397e-19, -6.315267468e-21, 1.817206187e-22, 1.303745561e-24, -4.327463176e-26),
    5: (0.0, 0.0, -3.044881706e-05, 0.0, 1.143040846e-07, 0.0, -5.780794296e-11, 0.0, -2.991677388e-15, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    19: (-115.5296328, -0.0004825969245, 0.001547674504, -0.0005017262288, 2.361636746e-05, 9.892470914e-06, -1.259475102e-06, -7.870898351e-08, 1.693731998e-08, 3.180909869e-10, -1.175784046e-10, -5.731586381e-13, 4.716136056e-13, -1.482044474e-16, -1.104006173e-15, 2.092083165e-18, 1.40474536e-18, -2.189098996e-21, -7.528969642e-22),
    20: (2.84172658, -0.0007383456856, 0.0002323270573, -0.0001201176451, -2.099264954e-05, 8.704897682e-06, 8.944815871e-08, -2.24826651e-07, 6.717377239e-09, 3.271661134e-09, -1.671490508e-10, -2.735005319e-11, 1.769980415e-12, 1.304432112e-13, -9.762996525e-15, -3.296155048e-16, 2.753508671e-17, 3.414418777e-19, -3.147585736e-20),
    21: (0.0, 0.0, -1.706536585e-06, 0.0, -2.166355292e-08, 0.0, 7.536164635e-12, 0.0, 2.417046001e-15, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d22, d25, d34, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (-3.9261, 3.1028, 1.53158),  # 1
        (-6.6674, 9.2268, None),
        (87.9406, 1.7243, 1.6968),
        (17.5353, 7.2616, None),
        (54.2864, 1.2408, 1.804),  # 5
        (14.2107, 14.918, None),
        (-15.9688, 4.5125, 1.59282),
        (-22.0377, 0.1922, None),
        (-187.1105, 3.3112, 1.83481),
        (-50.1636, 1.7243, None),  # 10
        (109.2648, 5.8546, 1.90366),
        (-134.3402, 21.2535, None),
        (53.6247, 10.9636, 1.59282),
        (-38.6576, 5.0139, None),
        (21.6966, 6.6322, 1.59282),  # 15
        (-21.8692, 1.418, 1.80518),
        (19.6183, 7.1138, 1.497),
        (-35.1083, 4.4075, None),
        (24.1707, 3.1734, 1.491),
        (39.603, 25.169, None),  # 20
        (-41.1759, 13.4971, 1.834),
        (-24.3035, d22, None),
        (75.929, 11.1603, 1.83481),
        (-29.2766, 2.2063, 1.84666),
        (-104.0156, d25, None),  # 25
        (42.2806, 6.7602, 1.89286),
        (18.8129, 0.8641, None),
        (47.3959, 3.5848, 1.90366),
        (-62.062, 5.092, None),
        (-17.9944, 3.8293, 1.84666),  # 30
        (27.2161, 8.973, 1.59282),
        (-26.3998, 7.0962, None),
        (148.9135, 4.8282, 1.497),
        (-28.1958, d34, None),
        (86.4463, 4.8269, 1.89286),  # 35
        (-100.497, 12.4105, None),
        (0.0, 22.2759, 1.51633),
        (0.0, d38, None),  # 38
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
