"""Zoom lens, 16 elements, 16.48 to 33.95 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.82  # no value depends on it

POSITIONS = {  # d8, d13, d14, d17, d21, d30
    1: (21.23, 7.91, 16.57, 1.6, 6.38, 17.990026),
    2: (6.87, 9.54, 6.92, 9.27, 1.39, 26.384729),
    3: (1.81, 7.22, 1.79, 13.32, -1.05, 35.642038),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 8.27957e-06, -1.12868e-08, 3.62576e-11, -8.45964e-14, 1.31912e-16, -1.20674e-19, 4.82227e-23),
    2: (-0.906533, -1.33767e-06, -2.39706e-08, -9.743e-11, 6.82097e-13, -3.01059e-15, 4.00625e-18, 0.0),
    3: (0.0, -4.93182e-06, -1.3305e-07, 1.17384e-09, -3.87643e-12, 6.67554e-15, -6.57058e-18, 3.26457e-21),
    4: (0.0, 9.66771e-06, -1.17661e-07, 1.60042e-09, -6.68028e-12, 1.7259e-14, -1.9848e-17, 0.0),
    27: (0.0, -8.0403e-05, 3.42699e-07, -1.25932e-09, 4.11715e-12, -7.36149e-15, 5.66865e-18, -1.9315e-20),
    28: (0.0, -5.80671e-05, 3.47389e-07, -1.09234e-09, 2.84356e-12, -3.85208e-15, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d13, d14, d17, d21, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (3000.0, 2.5, 1.58313),  # 1
        (15.916, 9.46, None),
        (-3000.0, 2.0, 1.854),
        (101.368, 5.42, None),
        (-49.454, 1.22, 1.59522),  # 5
        (87.148, 0.15, None),
        (45.027, 4.37, 1.84666),
        (-800.0, d8, None),
        (76.213, 2.78, 1.85478),
        (-331.698, 0.15, None),  # 10
        (53.945, 1.04, 1.92286),
        (23.773, 4.93, 1.53172),
        (370.217, d13, None),
        (0.0, d14, None),
        (27.198, 1.25, 2.00069),  # 15
        (19.466, 8.88, 1.53775),
        (-92.152, d17, None),
        (-75.283, 4.03, 1.92286),
        (-22.118, 0.97, 1.834),
        (127.842, 3.47, None),  # 20
        (0.0, d21, None),
        (29.19, 11.06, 1.497),
        (-49.654, 0.15, None),
        (44.754, 9.79, 1.497),
        (-29.008, 1.23, 2.0509),  # 25
        (247.428, 4.18, None),
        (-64.441, 1.9, 1.854),
        (-504.93, 0.15, None),
        (214.873, 3.1, 1.92286),
        (-140.812, d30, None),  # 30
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
