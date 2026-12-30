"""Zoom lens, 23 elements, 8.196 to 158.191 mm, f/1.88 to 2.37. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 0.41  # no value depends on it

POSITIONS = {  # d12, d19, d22, d25, d31
    1: (1.161, 1.091, 60.186, 9.939, 38.281),
    2: (45.444, 4.422, 4.838, 12.336, 43.618),
    3: (60.896, 2.385, 12.401, 1.095, 33.882),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-0.60962176, 1.5141259e-07, -2.9924496e-10, 5.8726417e-13, -6.512448e-16, 4.73199e-19, -2.2644236e-22, 7.0734534e-26, -1.3423934e-29, 1.1908587e-33),
    11: (0.0, -6.2338098e-08, -2.9270662e-10, 5.3394072e-13, -7.3671553e-16, 6.7924116e-19, -4.4858248e-22, 2.0759834e-25, -6.0993422e-29, 8.3507726e-33),
    13: (0.0, 5.8354262e-06, 5.5505835e-08, -2.5824538e-09, 5.8516843e-11, -7.7844069e-13, 6.2884312e-15, -3.0459599e-17, 8.1448306e-20, -9.2418228e-23),
    22: (-508.42153, 1.8183499e-06, -5.6579384e-08, 2.8741852e-09, -7.5311255e-11, 1.1964776e-12, -1.1568254e-14, 6.526906e-17, -1.9342408e-19, 2.2501369e-22),
    23: (0.0, 3.0018396e-07, 6.0029159e-08, -3.3070585e-09, 1.0130968e-10, -1.7821863e-12, 1.8426757e-14, -1.0860614e-16, 3.2823515e-19, -3.7553553e-22),
}  # fmt: skip


def rows(d12, d19, d22, d25, d31):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (-242.79686, 2.5, 1.8061),  # 1
        (149.46893, 1.96, None),
        (174.47401, 11.486, 1.43387),
        (-225.79409, 0.12, None),
        (-739.31515, 5.004, 1.43387),  # 5
        (-198.04546, 9.035, None),
        (85.786, 14.183, 1.43387),
        (-1497.21815, 3.038, None),
        (-385.00108, 5.795, 1.43387),
        (-136.13896, 1.572, None),  # 10
        (72.32852, 6.119, 1.788),
        (162.0356, d12, None),
        (182.1092, 0.8, 2.001),
        (18.87521, 5.26, None),
        (-73.41286, 0.8, 1.91082),  # 15
        (220.63551, 0.998, None),
        (-113.76569, 6.812, 1.89286),
        (-14.85434, 1.0, 1.90043),
        (364.92076, d19, None),
        (48.03301, 2.849, 1.74852),  # 20
        (-161.70118, 1.0, 1.89286),
        (-304.40743, d22, None),
        (-28.84332, 0.81, 1.83899),
        (34.02399, 3.05, 1.84661),
        (-204.63827, d25, None),  # 25
        (0.0, 2.1, None),
        (320.09289, 3.162, 2.001),
        (-55.92957, 0.12, None),
        (116.58063, 5.252, 1.51599),
        (-33.79985, 0.8, 2.001),  # 30
        (-94.54865, d31, None),
        (88.69842, 5.457, 1.51633),
        (-50.27183, 0.12, None),
        (39.25787, 5.849, 1.48749),
        (-61.05603, 0.8, 1.95375),  # 35
        (29.65362, 0.997, None),
        (29.7032, 8.239, 1.615),
        (-30.24349, 0.8, 1.9537),
        (-272.6695, 1.134, None),
        (144.65471, 3.091, 1.95303),  # 40
        (-80.43761, 0.3, None),
        (0.0, 1.0, 1.51633),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, 10.205, None),  # 45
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
