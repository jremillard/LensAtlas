"""Zoom lens, 28 elements, 4.5 to 63 mm, f/1.9 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33
EPD = 0.23  # no value depends on it

POSITIONS = {  # d20, d29, d32, d53
    1: (0.46, 41.33, 11.7, 7.890335),
    2: (20.65, 18.38, 14.46, 7.889858),
    3: (32.39, 6.39, 14.71, 7.889082),
    4: (39.66, 2.74, 11.09, 7.887722),
    5: (44.52, 7.92, 1.05, 7.927166),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (122.038, -3.54481e-06, 2.53837e-06, -3.22306e-08, -2.87657e-10, 8.19704e-12, -2.0766e-13, 1.05404e-14, -1.0657e-16, -2.16883e-18, 1.95302e-20),
    10: (3.15543, 1.61406e-06, 4.70704e-07, 1.49821e-08, -3.45419e-10, -5.08156e-12, -1.36646e-13, -1.62543e-14, 8.18824e-16, -3.16884e-18, -1.38102e-19),
    13: (-13.1207, -1.74721e-06, 5.60204e-07, -7.67941e-09, 1.39013e-10, 7.56092e-12, 4.25359e-13, -5.62862e-15, -3.11847e-16, -5.85101e-18, 3.05178e-19),
}  # fmt: skip


def rows(d20, d29, d32, d53):
    """Surfaces 1 to 53: radius (0 is flat), thickness, index."""
    return [
        (497.51526, 2.5, 1.7725),  # 1
        (32.22262, 17.10285, None),
        (202.46621, 1.85, 1.696797),
        (67.56483, 11.16361, None),
        (-106.12685, 1.75, 1.696797),  # 5
        (1541.34595, 0.15, None),
        (88.29891, 6.06785, 1.89676),
        (991.67473, 3.16436, None),
        (-441.08762, 5.01983, 1.603112),
        (-100.73364, 8.09313, None),  # 10
        (2227.68601, 8.41372, 1.43875),
        (-62.7157, 1.65, 1.654115),
        (-155.24757, 0.15, None),
        (144.53792, 1.65, 1.84666),
        (59.0765, 11.78733, 1.43875),  # 15
        (-208.43782, 0.18, None),
        (160.71909, 11.28965, 1.496999),
        (-77.08056, 0.18, None),
        (72.77923, 9.55436, 1.5924),
        (-287.80489, d20, None),  # 20
        (30.11803, 0.75, 1.882997),
        (14.29638, 3.03136, None),
        (82.70942, 0.75, 1.834),
        (23.25465, 4.32342, None),
        (-27.37561, 5.07979, 1.784723),  # 25
        (-10.31612, 0.8, 1.882997),
        (-64.29573, 0.13706, None),
        (50.52808, 2.49788, 1.592701),
        (-77.05607, d29, None),
        (-26.56089, 0.75, 1.740999),  # 30
        (54.27546, 2.23907, 1.808095),
        (-172.65206, d32, None),
        (0.0, 1.4, None),
        (542.88958, 3.08868, 1.72),
        (-60.67748, 0.15, None),  # 35
        (73.99391, 3.9077, 1.639999),
        (-96.76937, 0.22, None),
        (55.91255, 6.24462, 1.51633),
        (-41.37922, 1.0, 1.882997),
        (107.51631, 34.0, None),  # 40
        (71.70949, 5.19718, 1.567322),
        (-47.91739, 0.3, None),
        (-696.89119, 1.0, 1.882997),
        (21.68388, 6.16444, 1.51633),
        (-146.96232, 0.2, None),  # 45
        (34.21408, 7.74204, 1.51633),
        (-23.32121, 1.0, 1.882997),
        (82.17483, 0.87964, None),
        (45.55541, 6.21162, 1.51633),
        (-32.23243, 4.0, None),  # 50
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.5168),
        (0.0, d53, None),  # 53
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
