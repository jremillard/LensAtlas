"""Zoom lens, 27 elements, 3.85 to 53.9 mm, f/1.9 to 2.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 32
EPD = 0.19  # no value depends on it

POSITIONS = {  # d19, d28, d31, d52
    1: (0.49, 41.77, 11.7, 6.600712),
    2: (19.89, 20.1, 13.98, 6.602188),
    3: (31.14, 8.49, 14.34, 6.591349),
    4: (38.1, 4.16, 11.7, 6.599361),
    5: (42.85, 7.29, 3.83, 6.593075),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (5.31002, -2.9341e-05, 3.43635e-06, -3.55248e-08, -2.83495e-10, 1.32522e-11, -3.90687e-13, 5.61324e-15, -9.82135e-18, 0.0, 0.0),
    10: (2.65305, -5.49042e-06, 1.00167e-06, 2.597e-08, -6.30003e-10, -9.25794e-12, 3.10208e-13, -5.79758e-14, 2.64339e-15, -2.28424e-17, -2.6475e-19),
    12: (-3.70766, 1.38034e-06, 1.17206e-06, -1.52397e-09, -2.10878e-10, 2.13635e-11, 1.10236e-12, -9.48024e-15, -6.4579e-16, -1.45634e-17, 5.37441e-19),
}  # fmt: skip


def rows(d19, d28, d31, d52):
    """Surfaces 1 to 52: radius (0 is flat), thickness, index."""
    return [
        (148.91537, 2.25, 1.882997),  # 1
        (32.00289, 19.18937, None),
        (101.28248, 1.8, 1.696797),
        (49.39466, 16.06047, None),
        (-73.30027, 1.7, 1.696797),  # 5
        (164.2861, 0.135, None),
        (88.68896, 6.39879, 1.84666),
        (388.70383, 1.90684, None),
        (326.72064, 6.85086, 1.603112),
        (-113.5101, 4.27187, None),  # 10
        (166.54947, 7.66954, 1.43875),
        (-92.2305, 0.135, None),
        (128.41169, 1.7, 1.84666),
        (56.76114, 14.66533, 1.43875),
        (-143.72107, 0.162, None),  # 15
        (164.57698, 13.21487, 1.496999),
        (-64.07857, 0.162, None),
        (105.86978, 5.42663, 1.5924),
        (1639.56228, d19, None),
        (64.62195, 0.9, 1.882997),  # 20
        (16.17516, 4.01943, None),
        (-83.29858, 0.9, 1.834),
        (39.58667, 2.68185, None),
        (-200.9753, 5.85821, 1.784723),
        (-12.63264, 0.9, 1.882997),  # 25
        (-533.45474, 0.12819, None),
        (42.89063, 2.41461, 1.592701),
        (-145.50059, d28, None),
        (-25.95493, 0.8, 1.740999),
        (43.44434, 2.2496, 1.808095),  # 30
        (-427.71274, d31, None),
        (0.0, 1.4, None),
        (4615.65877, 2.98519, 1.72342),
        (-58.53296, 0.15, None),
        (63.01824, 4.46957, 1.639999),  # 35
        (-78.96423, 0.22, None),
        (56.57823, 6.76527, 1.51633),
        (-39.18587, 1.0, 1.882997),
        (112.03673, 34.0, None),
        (68.23275, 5.15077, 1.567322),  # 40
        (-53.02455, 0.3, None),
        (521.27243, 1.0, 1.882997),
        (17.37609, 6.40031, 1.51633),
        (-383.7155, 0.2, None),
        (32.63023, 7.45733, 1.51633),  # 45
        (-25.09727, 1.0, 1.882997),
        (88.93537, 0.87964, None),
        (39.08867, 6.24935, 1.48749),
        (-29.13439, 4.0, None),
        (0.0, 33.0, 1.60859),  # 50
        (0.0, 13.2, 1.5168),
        (0.0, d52, None),  # 52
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
