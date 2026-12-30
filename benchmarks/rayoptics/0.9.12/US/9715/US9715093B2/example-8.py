"""Zoom lens, 23 elements, 8.185 to 158.782 mm, f/1.85 to 2.37. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 0.41  # no value depends on it

POSITIONS = {  # d12, d19, d22, d25, d31
    1: (1.336, 1.004, 68.225, 9.16, 32.187),
    2: (48.663, 2.944, 8.286, 12.934, 39.084),
    3: (65.527, 0.517, 3.223, 3.335, 39.311),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (0.0, -1.8736383e-07, 4.8284192e-10, -1.4001153e-12, 2.3072947e-15, -2.3650345e-18, 1.5286517e-21, -6.0552669e-25, 1.3414675e-28, -1.272304e-32),
    11: (0.0, 4.62734e-08, -4.3359085e-10, 1.3817174e-12, -2.7214189e-15, 3.5088272e-18, -3.0011821e-21, 1.6449065e-24, -5.2328897e-28, 7.3340298e-32),
    13: (0.0, 1.8081717e-06, 4.2864188e-08, -2.1922327e-09, 4.9805438e-11, -6.4524971e-13, 5.0437676e-15, -2.3605723e-17, 6.1002435e-20, -6.700343e-23),
    25: (0.0, 1.5397658e-06, -1.2327698e-07, 5.3663705e-09, -1.3788295e-10, 2.1950591e-12, -2.1955598e-14, 1.3446434e-16, -4.6118086e-19, 6.7900401e-22),
}  # fmt: skip


def rows(d12, d19, d22, d25, d31):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (-224.44217, 2.0, 1.8061),  # 1
        (184.74111, 3.478, None),
        (255.95001, 13.139, 1.437),
        (-167.70628, 0.12, None),
        (2176.65264, 6.339, 1.43387),  # 5
        (-207.74351, 10.221, None),
        (112.19143, 4.916, 1.43387),
        (208.88617, 0.141, None),
        (123.52064, 12.848, 1.43387),
        (-192.85031, 0.471, None),  # 10
        (75.23698, 4.08, 1.804),
        (117.86517, d12, None),
        (170.91562, 0.8, 2.001),
        (19.42359, 4.762, None),
        (-76.88205, 0.8, 1.90043),  # 15
        (65.92338, 1.434, None),
        (-326.87336, 6.797, 1.89286),
        (-14.88527, 1.0, 1.90043),
        (-1332.59849, d19, None),
        (50.11285, 4.241, 1.60514),  # 20
        (-41.48801, 1.0, 1.67051),
        (-116.83762, d22, None),
        (-29.28056, 0.997, 1.7848),
        (40.59795, 3.083, 1.89286),
        (-880.2426, d25, None),  # 25
        (0.0, 2.099, None),
        (3213.98487, 3.916, 1.91082),
        (-46.53364, 1.511, None),
        (73.43708, 6.903, 1.53805),
        (-35.35261, 0.8, 1.99999),  # 30
        (-122.40701, d31, None),
        (357.23489, 4.577, 1.54667),
        (-44.79616, 0.23, None),
        (60.67153, 5.302, 1.54193),
        (-45.54953, 0.8, 1.95375),  # 35
        (49.83686, 0.708, None),
        (65.36944, 6.231, 1.62965),
        (-28.05082, 0.8, 1.91082),
        (-146.62404, 1.51, None),
        (90.27138, 10.059, 1.75084),  # 40
        (-69.1665, 0.3, None),
        (0.0, 1.32, 1.51633),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, 10.831, None),  # 45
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
