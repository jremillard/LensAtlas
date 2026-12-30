"""Zoom lens, 20 elements, 29 to 294 mm, f/3.63 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d23, d36
    1: (0.76465, 32.30941, 9.97212, 17.82244, 50.49823),
    2: (19.63255, 18.92869, 11.34392, 13.70705, 75.19054),
    3: (67.95868, 7.68513, 20.61456, 5.05152, 116.48131),
    4: (93.09529, 1.15708, 24.60172, 3.19284, 122.31625),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    6: (2.1155, 1.1275e-06, 1.0944e-06, 1.4691e-07, -6.298e-10, -1.3207e-10, -7.2066e-12, 0.0, 4.7008e-14),
}  # fmt: skip


def rows(d5, d13, d19, d23, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (132.4066, 2.0, 1.834),  # 1
        (77.5451, 9.0, 1.49782),
        (854.3724, 0.1, None),
        (89.068, 7.5, 1.49782),
        (1038.6458, d5, None),  # 5
        (66.7926, 1.7, 1.772789),
        (19.3055, 8.5, None),
        (-41.6467, 1.5, 1.772789),
        (53.4618, 3.6482, None),
        (45.149, 6.5, 1.69911),  # 10
        (-32.322, 1.2, None),
        (-24.991, 1.4, 1.840421),
        (-90.6965, d13, None),
        (0.0, 2.0, None),
        (65.1652, 5.5, 1.5168),  # 15
        (-50.0773, 0.1, None),
        (58.2695, 6.0, 1.48749),
        (-46.0907, 1.7, 1.834),
        (3645.4902, d19, None),
        (-63.5089, 3.0, 1.648311),  # 20
        (-36.5188, 0.8, None),
        (-30.6473, 1.6, 1.603001),
        (-255.2228, d23, None),
        (-104.9337, 1.8, 1.834),
        (74.2827, 7.0, 1.48749),  # 25
        (-34.4285, 0.1, None),
        (36.2477, 8.5, 1.651599),
        (-79.3479, 0.1, None),
        (94.9143, 7.0, 1.48749),
        (-39.0224, 2.0, 1.834),  # 30
        (296.9761, 2.0, None),
        (-122.9844, 1.7, 1.840421),
        (23.3521, 9.0, 1.648311),
        (-90.9369, 2.5, None),
        (-36.5081, 2.5, 1.796681),  # 35
        (-49.2418, d36, None),  # 36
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
