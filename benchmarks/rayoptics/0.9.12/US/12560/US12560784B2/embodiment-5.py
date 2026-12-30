"""Wide projection lens, 60.7 degrees half field, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.38  # no value depends on it

POSITIONS = {  # object distance, d4, d6, d9, d33
    1: (10900.0, 13.521, 20.881, 2.844, 15.128),
    2: (1450.0, 13.775, 21.359, 2.112, 15.128),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-9.778, 0.000313999, -2.60295e-06, 6.22622e-08, -3.32841e-09, 6.25208e-11, -1.1869e-12, 3.67034e-14, -2.01958e-16, -1.67819e-17, 3.93865e-19, -3.34928e-21, 1.00736e-23, 0.0, 0.0),
    2: (-100.0, 0.000270566, 7.38868e-06, -8.18659e-08, -2.49448e-09, -7.29705e-11, 4.34518e-12, -1.56396e-13, 4.0974e-15, -5.097e-17, 2.11578e-19, 1.11805e-23, 2.56762e-24, 0.0, 0.0),
    18: (-16.228, 0.0, 4.67542e-05, 0.0, -5.58071e-07, 0.0, 1.42005e-09, 0.0, 1.86501e-12, 0.0, -2.59878e-14, 0.0, 2.76945e-17, 0.0, 3.10888e-20),
    19: (0.0, 0.0, 0.000119021, 0.0, -7.83004e-07, 0.0, 1.86419e-09, 0.0, 5.5255e-12, 0.0, -3.4353e-14, 0.0, -1.43094e-17, 0.0, -2.04785e-30),
}  # fmt: skip


def rows(d4, d6, d9, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (-29.011, 5.0, 1.5312),  # 1
        (-70.875, 17.779, None),
        (48.497, 2.2, 1.7292),
        (25.386, d4, None),
        (242.442, 1.8, 2.001),  # 5
        (19.366, d6, None),
        (-152.549, 1.5, 1.7292),
        (33.587, 6.5, 1.7618),
        (-89.211, d9, None),
        (49.655, 8.081, 1.7408),  # 10
        (-24.544, 1.5, 1.9229),
        (62.765, 6.2, 1.6727),
        (-32.915, 14.77, None),
        (0.0, 0.894, None),
        (-48.8, 1.0, 1.9004),  # 15
        (14.44, 5.384, 1.8697),
        (-64.985, 1.3, None),
        (-30.756, 1.5, 1.9515),
        (-60.415, 0.2, None),
        (42.102, 6.0, 1.5163),  # 20
        (-25.0, 1.5, 1.9004),
        (177.303, 0.5, None),
        (84.819, 6.938, 1.4875),
        (-22.79, 0.1, None),
        (-53.681, 1.2, 2.0007),  # 25
        (38.03, 8.6, 1.4875),
        (-31.043, 0.2, None),
        (-1132.273, 4.603, 1.497),
        (-47.659, 0.2, None),
        (113.148, 9.4, 1.497),  # 30
        (-34.806, 2.0, None),
        (0.0, 39.6, 1.5168),
        (0.0, d33, None),  # 33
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
