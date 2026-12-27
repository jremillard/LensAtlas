"""US11300764B2/example-2: zoom lens, 16 elements, 16.499 to 77.761 mm, f/4.12 to 4.13. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d21, d24
    1: (16.499, 4.12, 0.8, 19.731, 2.499, 4.241),
    2: (36.538, 4.13, 14.215, 6.65, 4.314, 17.05),
    3: (77.761, 4.13, 35.151, 2.034, 3.105, 31.033),
}

ASPHERES = {  # surface: K, A4, A5, ... A10
    6: (0.0, -1.4966116e-05, 2.4803547e-06, 1.0988494e-07, -1.3252893e-08, -1.5742775e-10, 2.7322906e-11, -1.9198265e-13),
    7: (0.0, -4.8836895e-05, 3.1121405e-06, 1.3659886e-07, -4.176477e-08, 2.8763475e-09, 1.8816394e-10, -1.8097317e-11),
    15: (0.0, -2.2251192e-05, 6.3217095e-06, -1.6604772e-06, 1.4695868e-07, 4.476735e-09, -1.3614374e-09, 3.9609326e-11),
    16: (0.0, -8.4475879e-07, 7.2024578e-06, -2.0575753e-06, 2.0514768e-07, 5.4178092e-09, -2.2676798e-09, 9.1845861e-11),
    20: (0.0, -4.5120903e-05, -1.5053854e-05, 9.0451192e-06, -2.6021055e-06, 3.9769025e-07, -3.1214244e-08, 9.7019543e-10),
    21: (0.0, 3.1124682e-05, -1.0787545e-05, 6.7602758e-06, -1.8891461e-06, 2.7813451e-07, -2.1199576e-08, 6.4468762e-10),
    25: (0.0, 1.3940193e-05, 1.891702e-06, -7.593436e-08, 1.1141342e-08, -1.1552052e-09, -5.8037554e-11, 7.621956e-12),
    26: (0.0, 3.7240038e-05, -3.0716491e-06, 2.0095116e-07, 3.8494441e-08, -4.0348499e-09, -7.973325e-11, 1.3365832e-11),
}  # fmt: skip


def rows(d5, d13, d21, d24):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (131.57797, 1.5, (1.84699, 22.65)),  # 1
        (67.5552, 5.403, (1.71053, 55.97)),
        (425.4974, 0.15, None),
        (58.77808, 4.988, (1.71727, 55.64)),
        (201.80604, d5, None),  # 5
        (416.64637, 1.5, (1.77322, 44.08)),
        (13.41082, 8.329, None),
        (-17.23302, 0.7, (1.70216, 49.39)),
        (-56.24107, 0.71, None),
        (105.60952, 3.078, (1.94595, 17.98)),  # 10
        (-41.31604, 1.393, None),
        (-20.80363, 0.7, (1.84699, 22.65)),
        (-31.68401, d13, None),
        (0.0, 0.5, None),  # 14: stop
        (18.85186, 5.206, (1.68948, 31.02)),  # 15
        (-116.01791, 2.093, None),
        (62.51501, 0.6, (1.84573, 22.71)),
        (12.14801, 3.609, (1.58163, 61.86)),
        (23.68045, 1.6, None),
        (16.74149, 5.994, (1.497, 81.61)),  # 20
        (-21.095, d21, None),
        (68.81562, 2.112, (1.85896, 22.73)),
        (-77.49432, 0.61, (1.8044, 39.59)),
        (17.95124, d24, None),
        (116.14419, 4.604, (1.58313, 59.38)),  # 25
        (-38.32872, 0.15, None),
        (-139.2176, 1.5, (1.74841, 53.16)),
        (34.13398, 4.468, (1.48749, 70.24)),
        (-517.25402, 12.405, None),
        (0.0, 2.85, (1.5168, 64.2)),  # 30
        (0.0, 1.0, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
