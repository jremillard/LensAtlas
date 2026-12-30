"""Zoom projection lens, 15 elements, 84 to 151 mm, f/2.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d14, d18, d29
    1: (9073.3, 0.86, 26.128, 4.742, 155.6954),
    2: (9073.3, 13.855, 16.674, 1.201, 155.6953),
    3: (9073.3, 25.269, 1.743, 4.717, 155.6983),
    4: (4546.1, 2.366, 26.128, 4.742, 155.6972),
    5: (4546.1, 15.361, 16.674, 1.201, 155.6983),
    6: (4546.1, 26.775, 1.743, 4.717, 155.704),
}


def rows(d5, d14, d18, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (143.3391, 3.0, 1.84666),  # 1
        (82.9569, 14.8, 1.62041),
        (666.2068, 0.1, None),
        (73.672, 12.2, 1.62041),
        (318.9764, d5, None),  # 5
        (106.0249, 1.7, 1.835),
        (33.3692, 15.0, None),
        (-223.6107, 1.7, 1.7725),
        (70.2043, 0.1, None),
        (53.3677, 8.5, 1.80518),  # 10
        (65607.9883, 5.85, None),
        (-56.4374, 2.0, 1.7725),
        (-300.0, 4.5, 1.80518),
        (-109.3596, d14, None),
        (316.5466, 2.0, 1.8042),  # 15
        (61.067, 2.0, None),
        (68.9191, 9.0, 1.8061),
        (-131.964, d18, None),
        (0.0, 8.65, None),
        (88.2355, 6.0, 1.835),  # 20
        (4314.0338, 1.8, None),
        (-169.7237, 2.0, 1.80518),
        (63.2025, 11.081, None),
        (0.0, 27.0, None),
        (355.4548, 17.3, 1.56907),  # 25
        (-71.8945, 1.0, None),
        (210.6063, 2.5, 1.834),
        (70.559, 18.7, 1.56907),
        (-250.802, d29, None),  # 29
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
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_6"] = focus(lens)
print(json.dumps(out))
