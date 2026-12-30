"""Zoom lens, 15 elements, 12.30 to 34.50 mm, f/3.6 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.62  # no value depends on it

POSITIONS = {  # d8, d14, d20, d27
    1: (34.57, 2.2, 7.7, 37.903295),
    2: (13.91, 6.34, 6.28, 45.762649),
    3: (2.5, 16.33, 2.2, 57.81296),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -2.4359e-05, 2.0991e-08, -2.3627e-11, -7.2657e-15),
    6: (0.0, 2.0405e-05, -1.1869e-07, 3.9686e-10, -7.1209e-13),
    22: (0.0, 9.7953e-06, 3.6036e-08, -3.437e-10, 0.0),
}  # fmt: skip


def rows(d8, d14, d20, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (82.699, 1.5, 1.804),  # 1
        (26.405, 3.24, None),
        (50.0, 1.5, 1.70885),
        (22.384, 12.23, None),
        (-1373.625, 1.8, 1.6),  # 5
        (35.996, 1.6, None),
        (40.052, 3.0, 1.84697),
        (93.006, d8, None),
        (49.975, 1.0, 1.80518),
        (33.006, 2.72, 1.48749),  # 10
        (528.516, 0.1, None),
        (22.025, 3.64, 1.516),
        (-17.554, 1.0, 1.76469),
        (-35.253, d14, None),
        (0.0, 1.5, None),  # 15
        (-27.88, 2.4, 1.84014),
        (-11.234, 1.0, 1.7725),
        (26.935, 0.0, None),
        (24.347, 1.9, 1.60839),
        (103.507, d20, None),  # 20
        (139.405, 4.18, 1.56907),
        (-16.041, 0.1, None),
        (-21.792, 4.48, 1.48749),
        (-11.77, 1.0, 1.80518),
        (-30.176, 0.1, None),  # 25
        (377.351, 2.74, 1.67447),
        (-46.476, d27, None),  # 27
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
