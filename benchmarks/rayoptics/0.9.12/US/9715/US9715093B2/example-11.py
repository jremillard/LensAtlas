"""Zoom lens, 23 elements, 8.196 to 181.531 mm, f/1.87 to 2.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 0.41  # no value depends on it

POSITIONS = {  # d12, d19, d22, d25, d31
    1: (1.503, 1.079, 61.291, 12.128, 40.7),
    2: (46.648, 5.358, 5.24, 14.907, 44.547),
    3: (62.122, 2.051, 14.325, 1.071, 37.132),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-0.60962176, 1.8955344e-07, -2.5979418e-10, 5.57413e-13, -7.0429422e-16, 6.184905e-19, -3.7324587e-22, 1.4647253e-25, -3.3208608e-29, 3.2643607e-33),
    11: (0.0, -6.7992348e-08, -2.3498651e-10, 4.4048679e-13, -6.7814207e-16, 7.4003938e-19, -5.8014804e-22, 3.0051516e-25, -9.0931637e-29, 1.2034512e-32),
    13: (0.0, 9.8123151e-06, 3.4172397e-08, -2.1946711e-09, 4.9808556e-11, -6.41353e-13, 4.9785743e-15, -2.3166168e-17, 5.9615225e-20, -6.5234416e-23),
    22: (-508.42153, 9.3739214e-06, -3.6906085e-08, 9.2500624e-10, -2.8514633e-11, 5.9183875e-13, -7.3876189e-15, 5.3289109e-17, -2.0447477e-19, 3.2228574e-22),
    23: (0.0, 6.6054306e-07, -2.2776331e-09, 5.4565746e-10, -3.0939176e-11, 8.4692884e-13, -1.2538868e-14, 1.0336716e-16, -4.4507341e-19, 7.7379069e-22),
}  # fmt: skip


def rows(d12, d19, d22, d25, d31):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (-181.75186, 2.5, 1.8061),  # 1
        (199.6476, 1.579, None),
        (226.50235, 9.158, 1.43387),
        (-566.82792, 0.12, None),
        (-6421.52351, 10.133, 1.43387),  # 5
        (-127.39359, 8.265, None),
        (89.0618, 16.655, 1.43387),
        (-423.24377, 1.801, None),
        (-302.52373, 5.295, 1.43387),
        (-142.92027, 2.596, None),  # 10
        (73.55268, 5.841, 1.788),
        (149.24825, d12, None),
        (715.23275, 0.8, 2.001),
        (19.27535, 5.6, None),
        (-57.75403, 0.8, 1.91082),  # 15
        (755.37489, 0.204, None),
        (-2964.48041, 7.714, 1.89286),
        (-15.08497, 1.0, 1.90043),
        (281.29673, d19, None),
        (40.62722, 5.017, 1.75714),  # 20
        (-756.91365, 1.0, 1.89286),
        (239.99576, d22, None),
        (-28.9864, 0.81, 1.83901),
        (43.34709, 2.679, 1.84661),
        (-137.35859, d25, None),  # 25
        (0.0, 2.1, None),
        (1010.84224, 3.362, 2.001),
        (-50.02966, 1.018, None),
        (83.56656, 5.828, 1.51599),
        (-36.45831, 0.8, 2.001),  # 30
        (-169.72957, d31, None),
        (78.49486, 5.235, 1.51633),
        (-59.19505, 0.14, None),
        (35.80047, 4.832, 1.48749),
        (-207.03961, 0.8, 1.95375),  # 35
        (26.40607, 1.104, None),
        (27.15449, 8.288, 1.51609),
        (-33.10806, 0.8, 1.93701),
        (-130.40893, 2.257, None),
        (158.96169, 4.523, 1.82981),  # 40
        (-78.91844, 0.3, None),
        (0.0, 1.0, 1.51633),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, 10.424, None),  # 45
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
