"""Wide projection zoom with an intermediate image, 4.13 to 4.42 mm, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 43
EPD = 0.21  # no value depends on it
DISTANCE = 900.0  # of the object

POSITIONS = {  # d32, d38, d47, d49, d57
    1: (63.7179, 2.0025, 4.2386, 2.0, 1.0),
    2: (56.5359, 9.1845, 3.4151, 2.8234, 1.0),
    3: (50.8358, 14.8846, 2.6847, 3.5538, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 3.30314e-06, -7.32079e-08, 1.39601e-11, 0.0),
    8: (-0.765051, 4.05865e-06, -1.41033e-07, -6.94927e-10, 2.19005e-12),
    19: (0.0, 7.31016e-06, -7.89825e-08, -8.76342e-12, 3.54858e-13),
    20: (0.0, 2.21846e-05, 1.25182e-09, -1.22389e-10, 4.47265e-13),
    29: (0.0, 7.02002e-05, -1.52154e-07, 6.11032e-11, 0.0),
    30: (0.0, 7.16074e-06, -1.072e-07, 1.68867e-11, 0.0),
}  # fmt: skip


def rows(d32, d38, d47, d49, d57):
    """Surfaces 1 to 57: radius (0 is flat), thickness, index."""
    return [
        (104.627, 4.5, 1.90366),  # 1
        (42.9422, 10.7688, None),
        (73.2087, 9.3434, 1.91),
        (249.158, 1.2, None),
        (74.0737, 2.5, 1.8042),  # 5
        (21.4462, 3.151, None),
        (22.5727, 3.2, 1.80835),
        (11.6368, 8.5374, None),
        (23.881, 5.5908, 1.74324),
        (197.8754, 1.3386, None),  # 10
        (-87.5573, 16.5366, 1.618),
        (-57.9027, 0.2, None),
        (39.9914, 5.5654, 1.497),
        (-33.3876, 1.6758, None),
        (-22.447, 1.0, 1.86966),  # 15
        (145.3558, 0.4494, None),
        (233.6759, 9.7991, 1.497),
        (-21.1077, 0.2, None),
        (-34.2724, 5.433, 1.68948),
        (-21.8758, 5.1707, None),  # 20
        (65.3809, 12.1331, 1.497),
        (-116.3496, 0.2, None),
        (127.7467, 7.3889, 1.92286),
        (-203.5109, 0.2, None),
        (27.531, 9.1649, 1.92286),  # 25
        (43.241, 14.1891, None),
        (-55.7337, 3.5, 1.80809),
        (31.018, 3.9697, None),
        (800.0, 3.0, 1.68948),
        (21.7578, 32.9292, None),  # 30
        (-101.5427, 12.7351, 1.83481),
        (-39.8605, d32, None),
        (145.6595, 5.9414, 1.8061),
        (-300.9006, 44.743, None),
        (-40.9078, 1.5, 1.73731),  # 35
        (64.754, 2.9517, None),
        (80.0068, 7.7935, 1.55032),
        (-34.4887, d38, None),
        (26.2839, 5.0328, 1.5927),
        (60.4066, 0.2, None),  # 40
        (27.3477, 1.5, 1.5678),
        (18.9537, 5.8893, None),
        (0.0, 23.4565, None),
        (-26.7316, 1.0, 1.738),
        (114.6063, 0.2, None),  # 45
        (95.5528, 5.9638, 1.437),
        (-31.0878, d47, None),
        (47.557, 7.6047, 1.497),
        (-59.4225, d49, None),
        (34.6095, 1.5, 1.738),  # 50
        (23.415, 6.1195, None),
        (28.9153, 8.3638, 1.437),
        (-150.812, 12.7106, None),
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
