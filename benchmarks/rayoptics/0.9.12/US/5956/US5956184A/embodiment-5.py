"""Zoom lens, 24 elements, 29 to 294 mm, f/4.09 to 5.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d16, d22, d25, d35, d41
    1: (1.00494, 32.14688, 1.40816, 19.74295, 5.4802, 38.02178),
    2: (24.02269, 15.4067, 5.5932, 15.55791, 8.94567, 49.20398),
    3: (76.3483, 2.89593, 7.61291, 13.5382, 7.40119, 78.64763),
    4: (95.33853, 1.51909, 17.33462, 3.8165, 0.99911, 101.30824),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    8: (-1.0, 3.1026e-07, 4.958e-06, -2.9651e-08, -4.1064e-09, 7.6692e-11, 8.5161e-12, 0.0, 4.8019e-15),
}  # fmt: skip


def rows(d7, d16, d22, d25, d35, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (274.9299, 2.0, 1.834),  # 1
        (116.4844, 10.0, 1.49782),
        (3239.4373, 0.1, None),
        (155.704, 6.5, 1.49782),
        (561.5546, 0.1, None),  # 5
        (97.3897, 9.0, 1.49782),
        (528.3524, d7, None),
        (80.9544, 1.8, 1.840421),
        (19.9359, 9.0, None),
        (-50.9656, 1.7, 1.840421),  # 10
        (38.397, 1.9319, None),
        (37.1924, 6.0, 1.74),
        (-51.1856, 2.7, None),
        (-22.9239, 1.6, 1.840421),
        (-58.7052, 2.5, 1.804581),  # 15
        (-35.6057, d16, None),
        (0.0, 1.1, None),
        (52.5071, 5.0, 1.5168),
        (-50.3699, 0.15, None),
        (32.749, 6.5, 1.5168),  # 20
        (-36.7913, 1.7, 1.834),
        (76.5301, d22, None),
        (64.1464, 3.5, 1.68893),
        (-60.2669, 1.6, 1.772789),
        (41.1154, d25, None),  # 25
        (-72.709, 1.6, 1.90265),
        (138.0658, 7.2, 1.49782),
        (-29.4373, 0.1, None),
        (635.7329, 3.6, 1.48749),
        (-113.0656, 0.15, None),  # 30
        (85.7827, 3.5, 1.48749),
        (-699.2121, 0.1, None),
        (37.0755, 8.0, 1.48749),
        (-81.4294, 2.0, 1.796681),
        (-467.4342, d35, None),  # 35
        (258821.36, 1.7, 1.840421),
        (37.9977, 3.5, 1.61293),
        (84.3733, 6.9662, None),
        (-43.8525, 1.7, 1.840421),
        (1017.9812, 6.4, 1.61293),  # 40
        (-39.6982, d41, None),  # 41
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
print(json.dumps(out))
