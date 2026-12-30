"""Zoom lens, 21 elements, 29 to 294 mm, f/3.58 to 5.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d20, d24, d32, d37
    1: (0.61899, 31.07668, 4.79787, 16.98256, 2.99619, 50.33526),
    2: (20.05467, 17.34213, 6.09358, 12.57714, 3.55277, 73.10152),
    3: (69.6929, 2.46035, 5.78464, 11.06194, 5.17212, 111.31263),
    4: (90.02974, 1.2731, 19.69966, 2.08077, 0.98658, 141.75561),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    6: (5.6392, 1.1693e-06, 2.3646e-06, 1.1611e-07, -2.7156e-09, -1.8851e-10, -5.4996e-13, 0.0, 2.1e-14),
}  # fmt: skip


def rows(d5, d14, d20, d24, d32, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (129.7932, 2.0, 1.834),  # 1
        (76.5215, 8.8, 1.49782),
        (577.277, 0.1, None),
        (83.9508, 7.8, 1.49782),
        (807.6217, d5, None),  # 5
        (95.7255, 1.7, 1.772789),
        (19.1058, 10.8312, None),
        (-43.1361, 1.5, 1.772789),
        (60.8648, 1.0, None),
        (43.3243, 5.8, 1.69911),  # 10
        (-37.6453, 1.2, None),
        (-25.6582, 1.4, 1.840421),
        (-189.107, 2.0, 1.69911),
        (-55.2533, d14, None),
        (0.0, 2.0, None),  # 15
        (325.0884, 5.0, 1.48749),
        (-44.3641, 0.1, None),
        (37.4722, 9.2, 1.48749),
        (-37.4722, 1.7, 1.834),
        (-390.7522, d20, None),  # 20
        (-66.3564, 3.8, 1.648311),
        (-34.92, 2.5, None),
        (-34.8062, 1.6, 1.603001),
        (399.5574, d24, None),
        (-387.8528, 1.8, 1.834),  # 25
        (52.9217, 7.0, 1.48749),
        (-52.9217, 0.1, None),
        (65.0568, 6.5, 1.60311),
        (-65.0568, 0.1, None),
        (52.4327, 7.5, 1.48749),  # 30
        (-52.4327, 2.0, 1.834),
        (-196.1241, d32, None),
        (391.8408, 1.8, 1.796681),
        (49.9188, 6.0, None),
        (-103.3138, 6.5, 1.648311),  # 35
        (-25.5877, 1.7, 1.796681),
        (-76.8143, d37, None),  # 37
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
