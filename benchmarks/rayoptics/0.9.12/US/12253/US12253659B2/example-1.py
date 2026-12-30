"""Wide projection zoom with an intermediate image, 5.68 to 6.28 mm, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 41
EPD = 0.28  # no value depends on it
DISTANCE = 900.0  # of the object

POSITIONS = {  # d30, d36, d38, d55
    1: (52.8021, 2.0019, 2.4425, 1.01393),
    2: (47.7296, 7.1524, 2.3645, 1.01268),
    3: (38.9031, 16.1022, 2.2413, 1.02179),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 7.78139e-07, 6.22294e-11, 0.0, 0.0, 0.0),
    4: (-0.729002, -1.03008e-05, -1.02602e-08, 9.72136e-12, -3.41056e-14, 2.69059e-18),
    7: (0.0, -6.65447e-07, -2.98202e-09, -2.03755e-11, 0.0, 0.0),
    8: (0.0, 7.2922e-06, 1.14483e-08, 0.0, 0.0, 0.0),
    27: (0.0, 8.16936e-06, -3.75272e-09, 1.28334e-12, 0.0, 0.0),
    28: (0.0, -3.87007e-07, -5.16193e-09, -7.44821e-13, 0.0, 0.0),
}  # fmt: skip


def rows(d30, d36, d38, d55):
    """Surfaces 1 to 55: radius (0 is flat), thickness, index."""
    return [
        (70.9512, 3.5, 1.83481),  # 1
        (43.8014, 16.2712, None),
        (48.6587, 3.5, 1.51633),
        (15.2061, 23.7915, None),
        (525.1173, 25.9559, 1.618),  # 5
        (881.515, 2.8252, None),
        (-42.4971, 5.2849, 1.58313),
        (-22.1428, 0.2002, None),
        (-89.9585, 9.4762, 1.55032),
        (-23.1654, 0.3153, None),  # 10
        (-23.0834, 2.0, 1.8081),
        (-4607.9746, 0.435, None),
        (1659.2913, 13.9085, 1.59282),
        (-36.9693, 0.7423, None),
        (10266.3584, 11.2534, 1.59282),  # 15
        (-64.3681, 0.204, None),
        (209.4906, 16.0883, 1.437),
        (-57.3902, 0.7637, None),
        (-54.7927, 2.5, 1.5927),
        (137.0332, 13.7627, None),  # 20
        (126.8343, 15.2519, 1.86966),
        (-154.4652, 0.7239, None),
        (43.3252, 12.4705, 1.86966),
        (68.4026, 24.151, None),
        (-57.4909, 20.8232, 1.85883),  # 25
        (-63.8976, 0.3632, None),
        (-667.8939, 3.0, 1.80998),
        (26.9144, 66.0019, None),
        (-1254.6149, 4.8507, 1.8042),
        (-93.9547, d30, None),  # 30
        (112.0155, 3.9534, 1.85883),
        (-565.7986, 3.0597, None),
        (-57.1739, 2.0, 1.65412),
        (54.0847, 0.2115, None),
        (53.8379, 9.0058, 1.55032),  # 35
        (-49.5779, d36, None),
        (27.7707, 6.1594, 1.5927),
        (107.6007, d38, None),
        (44.4616, 1.5, 1.5168),
        (19.2547, 5.2934, None),  # 40
        (0.0, 17.2672, None),
        (-23.7155, 1.5, 1.8061),
        (52.1797, 0.5088, None),
        (68.5293, 6.1854, 1.437),
        (-29.7547, 3.3309, None),  # 45
        (61.6494, 9.5263, 1.497),
        (-41.298, 3.0306, None),
        (58.9356, 2.0, 1.79952),
        (30.8812, 0.5717, None),
        (32.8384, 11.9127, 1.497),  # 50
        (-50.862, 20.7, None),
        (0.0, 25.0, 1.58913),
        (0.0, 1.0, None),
        (0.0, 3.0, 1.50847),
        (0.0, d55, None),  # 55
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
