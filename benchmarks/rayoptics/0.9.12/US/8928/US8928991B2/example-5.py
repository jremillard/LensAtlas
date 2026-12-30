"""Zoom lens, 21 elements, 30 to 150 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d21, d26
    1: (1.5, 38.25, 20.0),
    2: (32.58, 25.71, 1.47),
    3: (44.16, 1.5, 14.09),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    21: (6475.21, 7.28288e-07, 1.43818e-09, -1.89454e-11, -7.91776e-14, 9.52326e-16),
}  # fmt: skip


def rows(d14, d21, d26):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (295.01268, 2.66, 1.772499),  # 1
        (57.20621, 16.51744, None),
        (-126.03429, 2.375, 1.58913),
        (-752.89141, 1.04955, None),
        (92.29299, 4.75, 1.92286),  # 5
        (155.58877, 3.80686, None),
        (344.35398, 2.28, 1.805181),
        (126.07007, 14.08461, 1.58913),
        (-116.07149, 18.59321, None),
        (99.01089, 2.185, 1.805181),  # 10
        (55.58844, 16.67748, 1.496999),
        (-195.44112, 0.19, None),
        (66.75712, 8.88535, 1.59522),
        (752.8962, d14, None),
        (98.72346, 1.235, 1.816),  # 15
        (30.28261, 4.84874, None),
        (-55.04852, 1.14, 1.58913),
        (29.02742, 4.45572, 1.808095),
        (683.54291, 1.82601, None),
        (-43.07889, 1.235, 1.772499),  # 20
        (1337.7363, d21, None),
        (66.18922, 1.235, 1.834),
        (34.65998, 3.06641, 1.48749),
        (-157.47489, 0.19, None),
        (90.68628, 1.90796, 1.58913),  # 25
        (-244.91474, d26, None),
        (0.0, 1.49938, None),
        (31.00767, 1.425, 1.755199),
        (19.78262, 3.46411, 1.59201),
        (83.92386, 14.71759, None),  # 30
        (48.39285, 3.81455, 1.761821),
        (-23.3822, 1.2, 1.749505),
        (24.14287, 15.00026, None),
        (37.69649, 7.47218, 1.496999),
        (-31.38922, 4.19375, None),  # 35
        (-28.03877, 1.2, 1.90366),
        (-56.90913, 46.04769, None),  # 37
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
