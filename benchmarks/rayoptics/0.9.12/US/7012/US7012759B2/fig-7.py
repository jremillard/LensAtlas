"""Cinema zoom lens with an intermediate image, 42 elements, 7.257 to 2088.142 mm, f/1.45 to 12.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 29
EPD = 0.36  # no value depends on it

POSITIONS = {  # d14, d21, d28, d58, d66, d69, d81
    1: (1.026, 262.564, 1.563, 8.616, 111.358, 38.387, 5.019),
    2: (51.867, 202.199, 11.088, 8.616, 111.358, 38.387, 5.019),
    3: (122.026, 103.948, 39.178, 8.616, 111.358, 38.387, 5.019),
    4: (160.084, 49.493, 55.576, 8.616, 111.358, 38.387, 5.019),
    5: (167.824, 0.0, 97.329, 8.616, 111.358, 38.387, 5.019),
    6: (157.9, 34.351, 72.903, 99.467, 53.699, 5.195, 5.019),
    7: (167.823, 0.0, 97.329, 105.316, 0.0, 53.1, 5.019),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    13: (-0.1600976, 6.9210418e-09, 2.231321e-13, 1.1852054e-17, -2.0918949e-21, 2.2579263e-25, 8.179942e-30, -1.2582071e-33),
    16: (0.9059289, -4.3564263e-07, -1.3760665e-10, 1.1349273e-14, -3.8588303e-17, 1.5211558e-20, -5.1726796e-25, -2.0900671e-27),
    19: (0.0, -6.5866466e-08, -3.2305127e-11, -3.5095033e-14, 4.03157e-17, -6.1913043e-21, -2.4403843e-23, 9.0865109e-27),
    20: (0.0, 3.4619978e-08, 4.2692157e-11, -7.082334e-14, -2.3957687e-17, 5.4513203e-20, -1.4597367e-23, -4.1263059e-27),
    30: (-0.8025959, -3.8556154e-07, -5.4410316e-10, 7.042751e-12, -8.5740313e-15, -5.2635786e-17, 1.0608042e-19, 7.5783088e-23),
    47: (0.0, -1.218451e-05, 1.2115245e-07, -3.0828524e-10, -5.7252449e-14, 0.0, 0.0, 0.0),
    54: (0.0, -2.743254e-06, -2.133804e-09, 1.668568e-11, -1.9544629e-14, 0.0, 0.0, 0.0),
    70: (-2.3, 3.877213e-07, 4.9168e-10, -1.461192e-12, -3.258352e-17, 4.664784e-18, -4.216175e-21, 0.0),
}  # fmt: skip


def rows(d14, d21, d28, d58, d66, d69, d81):
    """Surfaces 1 to 81: radius (0 is flat), thickness, index."""
    return [
        (1273.174, 10.255, 1.80099),  # 1
        (475.265, 1.538, None),
        (510.054, 10.255, 1.80099),
        (279.31, 14.066, None),
        (459.72, 19.331, 1.49699),  # 5
        (21434.63, 0.308, None),
        (800.941, 10.451, 1.49699),
        (27454.52, 0.308, None),
        (309.779, 13.334, 1.49699),
        (634.103, 0.308, None),  # 10
        (361.606, 17.818, 1.49699),
        (2023.306, 0.308, None),
        (172.93, 25.353, 1.49699),
        (568.502, d14, None),
        (330.425, 2.07, 1.77249),  # 15
        (73.838, 18.829, None),
        (726.741, 2.051, 1.77249),
        (102.189, 25.577, None),
        (-73.683, 6.352, 1.77249),
        (359.798, 9.948, 1.80809),  # 20
        (-116.821, d21, None),
        (-176.211, 5.797, 1.49699),
        (-69.609, 0.003, None),
        (144.415, 20.317, 1.49699),
        (-85.878, 2.051, 1.80349),  # 25
        (-282.651, 0.0, None),
        (85.718, 6.142, 1.49699),
        (157.754, d28, None),
        (0.0, 22.498, None),
        (-34.201, 2.051, 1.60729),  # 30
        (42.409, 2.743, 1.69894),
        (101.162, 4.085, None),
        (-82.3, 3.589, 1.60311),
        (-90.892, 3.444, 1.69894),
        (-39.457, 6.472, None),  # 35
        (51.2, 7.178, 1.49699),
        (55.671, 15.382, None),
        (67.546, 6.75, 1.49699),
        (-47.804, 3.076, 1.87399),
        (-74.62, 0.018, None),  # 40
        (95.357, 3.076, 1.87399),
        (35.06, 30.0, 1.43875),
        (-130.232, 68.459, None),
        (0.0, 2.051, None),
        (0.0, 2.051, 1.77249),  # 45
        (-341.189, 8.763, None),
        (-30.765, 4.102, 1.78469),
        (-36.525, 21.109, 1.5168),
        (-30.389, 0.308, None),
        (-160.796, 14.522, 1.5168),  # 50
        (-66.413, 0.308, None),
        (461.095, 8.39, 1.5168),
        (-109.832, 7.208, None),
        (247.113, 3.076, 1.84666),
        (57.348, 10.868, 1.49699),  # 55
        (-56.36, 0.289, None),
        (-73.106, 5.307, 1.63853),
        (-44.69, d58, None),
        (-28.736, 3.076, 1.834),
        (115.838, 2.771, None),  # 60
        (-31.347, 2.871, 1.8348),
        (-73.22, 2.468, None),
        (-57.858, 7.254, 1.84665),
        (-24.994, 0.005, None),
        (-29.067, 2.871, 1.804),  # 65
        (-49.737, d66, None),
        (507.291, 2.051, 1.74319),
        (104.703, 7.178, 1.49699),
        (-76.662, d69, None),
        (69.871, 8.624, 1.49699),  # 70
        (-663.734, 8.908, None),
        (-155.686, 3.076, 1.84665),
        (-1137.705, 0.202, None),
        (54.109, 8.05, 1.49699),
        (-73.493, 0.393, None),  # 75
        (-66.184, 2.871, 1.74319),
        (-99.535, 19.484, None),
        (0.0, 13.537, 1.51633),
        (0.0, 2.051, None),
        (0.0, 33.841, 1.60859),  # 80
        (0.0, d81, None),  # 81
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
print(json.dumps(out))
