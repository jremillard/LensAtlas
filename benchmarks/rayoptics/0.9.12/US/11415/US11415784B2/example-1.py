"""Projection zoom lens with an image inside, 25 elements, 3.93 to 4.32 mm, f/2.4 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 36
EPD = 0.2  # no value depends on it

POSITIONS = {  # d26, d29, d35, d42
    1: (94.7381, 16.3473, 1.9259, 0.4289),
    2: (88.5147, 18.8106, 1.3606, 4.7543),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-1.620293249, 0.00170357594, 4.05904062e-05, -1.11878205e-05, 7.00982088e-07, -3.68918996e-09, -1.93515572e-09, 7.73318916e-11, 1.91682004e-12, -1.72744475e-13, 3.7845296e-16, 1.84927216e-16, -2.38528025e-18, -1.08468875e-19, 2.07916268e-21, 3.38211732e-23, -7.96173114e-25, -4.42955106e-27, 1.18510455e-28),
    2: (-1.027063063, 0.00231078292, -0.000173028088, 1.78643738e-05, -1.16518228e-06, 4.68145024e-08, -7.17653489e-10, -3.85796226e-11, 1.69631027e-12, 1.37749504e-14, -1.16752607e-15, -1.99558949e-17, 9.50413282e-19, 7.02849658e-21, -2.01105554e-22, -1.00863053e-23, 2.18084807e-25, -4.37341534e-28, -9.5121837e-30),
    23: (-5.65068499, 5.79605334e-19, 0.000181101355, -3.48400133e-05, 2.46761491e-06, 2.22843484e-07, -4.03653989e-08, -4.98833252e-10, 3.89551888e-10, -1.34893568e-11, -1.56884187e-12, 1.03698414e-13, 2.28287109e-15, -3.04447917e-16, 1.33735506e-18, 4.10528475e-19, -6.87546189e-21, -2.12433728e-22, 5.07156915e-24),
    24: (-0.445682254, -7.29478021e-19, 0.000192494076, -2.52977434e-05, -3.26440369e-07, 5.4183631e-07, -3.48248734e-08, -4.93335359e-09, 6.49621459e-10, 4.39237469e-12, -3.91340769e-12, 1.18317676e-13, 9.88608851e-15, -5.67023604e-16, -7.53217441e-18, 1.00921441e-18, -8.50678823e-21, -6.43646818e-22, 1.22441375e-23),
}  # fmt: skip


def rows(d26, d29, d35, d42):
    """Surfaces 1 to 47: radius (0 is flat), thickness, index."""
    return [
        (-24.3429, 3.0773, 1.53158),  # 1
        (-152.9991, 4.6204, None),
        (34.7606, 1.3846, 1.8919),
        (19.2195, 5.4798, None),
        (36.2946, 1.0, 1.84666),  # 5
        (14.8707, 6.1153, None),
        (75.4493, 0.8457, 1.58913),
        (19.6745, 14.6316, None),
        (-17.325, 4.2109, 1.48749),
        (-30.1761, 1.8922, None),  # 10
        (-32.9626, 5.7247, 1.744),
        (-28.0063, 8.9759, None),
        (1041.4977, 5.574, 1.5168),
        (-36.2464, 0.154, None),
        (59.3086, 3.1485, 1.84666),  # 15
        (128.3643, 46.8504, None),
        (35.4296, 12.1767, 1.497),
        (-25.6672, 1.0846, 1.84666),
        (-35.2205, 1.6637, None),
        (-43.5278, 1.0769, 1.84666),  # 20
        (25.7549, 11.0101, 1.497),
        (-41.1762, 10.3984, None),
        (-50.9712, 2.8741, 1.51007),
        (-29.2426, 18.6246, None),
        (61.2034, 8.3645, 1.7725),  # 25
        (-253.1244, d26, None),
        (40.0925, 1.6538, 1.84666),
        (22.2043, 8.9429, 1.7495),
        (-334.1461, d29, None),
        (44.3763, 0.7769, 1.84666),  # 30
        (16.4904, 5.0825, 1.56883),
        (-14.0, 0.5, 1.56883),
        (-251.8494, 1.3927, None),
        (-19.1723, 1.1869, 1.84666),
        (-19.5208, d35, None),  # 35
        (0.0, 12.6508, None),
        (-16.3987, 3.3462, 1.651),
        (-8.5, 0.5, 1.651),
        (27.5838, 5.0683, 1.497),
        (-30.7966, 0.45, None),  # 40
        (77.6907, 6.9708, 1.497),
        (-24.5845, d42, None),
        (53.2978, 3.2439, 1.84666),
        (-403.1172, 11.5376, None),
        (0.0, 23.0769, 1.7432),  # 45
        (0.0, 0.8077, 1.51633),
        (0.0, 0.0042, None),  # 47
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
