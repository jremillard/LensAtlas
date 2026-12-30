"""Zoom lens, 32 elements, 15.543 to 685.467 mm, f/2.65 to 4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 31
EPD = 0.78  # no value depends on it

POSITIONS = {  # d10, d20, d22, d30
    1: (4.093, 288.05, 2.748, 3.175),
    2: (171.527, 50.48, 10.919, 65.139),
    3: (184.962, 2.645, 2.644, 107.814),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    11: (5.1978006, -5.6179641e-08, 2.1256666e-10, -6.7224391e-13, -5.2017806e-16, 9.8067854e-18, -2.9533599e-20, 4.2217045e-23, -3.0055552e-26, 8.5743244e-30),
    22: (-0.00188165, 3.8716579e-08, 9.6700213e-11, -3.4721244e-13, 1.0051913e-15, -1.9946647e-18, 2.5896349e-21, -2.0299096e-24, 8.5805728e-28, -1.4884778e-31),
    26: (-0.17680741, -4.0137341e-07, -2.6592637e-11, 2.551186e-13, -1.0048594e-15, 2.2076966e-18, -2.8835336e-21, 2.2521165e-24, -9.7464057e-28, 1.7972641e-31),
}  # fmt: skip


def rows(d10, d20, d22, d30):
    """Surfaces 1 to 61: radius (0 is flat), thickness, index."""
    return [
        (1010.82919, 4.4, 1.834),  # 1
        (314.18551, 3.893, None),
        (312.44099, 23.165, 1.433871),
        (-709.00335, 23.401, None),
        (298.42207, 14.713, 1.433871),  # 5
        (0.0, 0.12, None),
        (496.60605, 12.5, 1.433871),
        (0.0, 2.848, None),
        (173.16371, 11.48, 1.43875),
        (323.14342, d10, None),  # 10
        (3780647.12969, 2.417, 2.000694),
        (72.1628, 6.691, None),
        (-222.49576, 4.165, 1.882997),
        (103.81228, 8.626, None),
        (-90.28364, 2.033, 1.733997),  # 15
        (126.97156, 3.091, 1.89286),
        (544.32352, 0.182, None),
        (221.85553, 10.14, 1.805181),
        (-50.66805, 1.61, 1.804),
        (-192.25619, d20, None),  # 20
        (215.06832, 7.042, 1.437001),
        (-222.68472, d22, None),
        (115.43659, 7.336, 1.437001),
        (-811.68645, 1.885, 1.592701),
        (513.39583, 13.736, None),  # 25
        (184.1443, 7.001, 1.437001),
        (-291.51132, 0.121, None),
        (393.49464, 1.875, 1.84666),
        (157.82538, 9.209, 1.437001),
        (-141.70374, d30, None),  # 30
        (0.0, 5.213, None),
        (-144.91615, 2.094, 1.618),
        (43.22496, 0.137, None),
        (40.38876, 3.771, 1.805181),
        (85.11634, 2.602, None),  # 35
        (-142.15566, 0.875, 1.550323),
        (217.03316, 7.689, None),
        (-74.23921, 7.173, 1.81951),
        (-26.00835, 2.881, 1.740465),
        (37.72655, 9.014, 1.537492),  # 40
        (-71.54594, 0.123, None),
        (-388.06439, 1.764, 1.84666),
        (280.58003, 5.625, 1.8515),
        (-172.29265, 0.12, None),
        (44.47728, 2.587, 1.560497),  # 45
        (58.77914, 13.825, None),
        (183.85643, 30.156, 1.48749),
        (-78.39629, 0.711, None),
        (61.49689, 5.735, 1.560721),
        (-84.77847, 0.97, 1.81552),  # 50
        (42.88562, 1.0, None),
        (45.65338, 7.514, 1.43875),
        (-51.60602, 0.12, None),
        (-68.39834, 2.473, 1.559088),
        (-43.08993, 5.0, 1.903658),  # 55
        (-75.74559, 0.25, None),
        (0.0, 1.0, 1.51633),
        (0.0, 0.0, None),
        (0.0, 63.1, 1.608631),
        (0.0, 8.5, 1.51633),  # 60
        (0.0, 31.22, None),  # 61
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
