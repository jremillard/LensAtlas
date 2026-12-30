"""Zoom lens, 12 elements, 2.81 to 25.84 mm, f/1.76 to 2.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.14  # no value depends on it

POSITIONS = {  # d5, d10, d16, d19, d23
    1: (0.5, 14.3, 7.68, 1.0, 0.80234),
    2: (7.465, 7.335, 4.087, 4.593, 0.802153),
    3: (13.2, 1.6, 3.61, 5.07, 0.802237),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -5.2747e-05, -1.2407e-05, 1.2032e-06, -3.1716e-08),
    17: (0.0, -6.9601e-05, 1.6009e-06, -6.7896e-08, 1.2194e-09),
    20: (0.0, -0.00019629, -1.1175e-06, 6.9309e-08, -1.4446e-09),
}  # fmt: skip


def rows(d5, d10, d16, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (38.3973, 0.7, 1.84666),  # 1
        (18.1212, 3.06, 1.603),
        (-152.9985, 0.2, None),
        (17.183, 2.09, 1.755),
        (61.421, d5, None),  # 5
        (60.5802, 0.4, 1.883),
        (5.4893, 2.0, None),
        (-7.2609, 0.4, 1.835),
        (5.8376, 1.83, 1.92286),
        (-41.6015, d10, None),  # 10
        (-46.0129, 0.6, 1.7725),
        (-54.1124, 1.0, None),
        (0.0, 3.6, None),
        (22.4317, 2.26, 1.5168),
        (-7.1997, 0.4, 1.883),  # 15
        (-12.0271, d16, None),
        (38.3138, 2.24, 1.603),
        (-8.9575, 0.4, 1.84666),
        (-14.0066, d19, None),
        (-50.0, 1.24, 1.58913),  # 20
        (-13.6205, 0.4, None),
        (0.0, 13.88, 1.5168),
        (0.0, d23, None),  # 23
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
