"""Wide projection zoom with an intermediate image, 4.15 to 4.45 mm, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 41
EPD = 0.21  # no value depends on it
DISTANCE = 900.0  # of the object

POSITIONS = {  # d32, d38, d47, d53, d57
    1: (61.5007, 2.0, 3.873, 12.7, 1.0),
    2: (54.5514, 8.9493, 3.4453, 13.1277, 1.0),
    3: (45.8536, 17.6471, 2.8438, 13.7292, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -9.2559e-06, -5.8815e-08, 2.38914e-11, 0.0, 0.0),
    8: (-0.8311, -2.0533e-05, -1.45537e-07, -2.45145e-10, 1.4893e-12, 0.0),
    19: (0.0, 1.67567e-05, -1.24548e-07, 2.59137e-10, -8.49584e-13, 2.12524e-15),
    20: (0.0, 3.00558e-05, -1.99833e-08, -1.05179e-10, 3.86888e-13, -2.40991e-17),
    29: (0.0, 6.2788e-05, -1.54311e-07, 7.7176e-11, 0.0, 0.0),
    30: (0.0, 3.16302e-06, -1.09572e-07, 3.14237e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d32, d38, d47, d53, d57):
    """Surfaces 1 to 57: radius (0 is flat), thickness, index."""
    return [
        (74.9262, 4.5, 1.90366),  # 1
        (45.5855, 14.5112, None),
        (100.1642, 7.0268, 1.72342),
        (245.4861, 1.2, None),
        (75.4173, 2.5, 1.8042),  # 5
        (21.4953, 5.3374, None),
        (23.4189, 3.2, 1.80998),
        (11.4799, 7.9779, None),
        (26.9548, 5.0583, 1.8061),
        (372.52, 1.2985, None),  # 10
        (-75.3744, 16.786, 1.618),
        (-41.6872, 0.2, None),
        (34.6193, 5.8547, 1.497),
        (-45.9697, 1.5764, None),
        (-25.6273, 1.0, 1.86966),  # 15
        (103.1901, 1.13, None),
        (-450.9115, 8.6543, 1.497),
        (-19.4954, 0.2, None),
        (-36.6963, 5.0773, 1.68948),
        (-25.0, 3.7343, None),  # 20
        (61.9294, 13.5615, 1.497),
        (-75.7085, 0.3052, None),
        (76.4373, 7.4497, 1.92286),
        (-1979.8755, 0.2, None),
        (27.8082, 8.4973, 1.92286),  # 25
        (45.5946, 12.7338, None),
        (-59.3169, 3.5, 1.80809),
        (31.3082, 5.1661, None),
        (500.0, 3.0, 1.68948),
        (21.7033, 30.5618, None),  # 30
        (-112.5661, 12.0766, 1.83481),
        (-39.6355, d32, None),
        (176.7996, 5.6655, 1.8061),
        (-203.167, 43.212, None),
        (-40.2535, 1.5, 1.738),  # 35
        (67.6906, 2.9182, None),
        (86.1586, 7.7712, 1.55032),
        (-33.8108, d38, None),
        (26.2856, 4.9326, 1.5927),
        (61.9671, 1.9044, None),  # 40
        (0.0, 0.2, None),
        (25.8435, 1.5, 1.56883),
        (17.7929, 28.0177, None),
        (-24.4142, 1.0, 1.738),
        (708.7531, 0.2012, None),  # 45
        (134.5111, 6.7079, 1.437),
        (-29.7571, d47, None),
        (52.5499, 8.1694, 1.497),
        (-52.5499, 0.2, None),
        (39.2032, 1.5, 1.738),  # 50
        (22.6351, 1.4719, None),
        (24.5982, 9.179, 1.437),
        (-252.1996, d53, None),
        (0.0, 25.0, 1.58913),
        (0.0, 1.0, None),  # 55
        (0.0, 3.0, 1.50847),
        (0.0, d57, None),  # 57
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
lens = build(table, distance=DISTANCE)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_3"] = focus(lens)
print(json.dumps(out))
