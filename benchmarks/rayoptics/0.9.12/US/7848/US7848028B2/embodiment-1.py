"""Zoom lens, 15 elements, 1 to 28.135 mm, f/2.87 to 4.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d12, d18, d20, d23, d26, d28
    1: (0.145, 10.439, 0.291, 3.091, 0.349, 1.404, 0.133438),
    2: (5.116, 3.854, 1.739, 1.643, 0.838, 2.181, 0.135084),
    3: (8.744, 0.913, 2.826, 0.556, 1.51, 3.411, 0.134696),
    4: (10.136, 0.387, 3.188, 0.194, 3.41, 1.479, 0.134633),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (1.247762, -0.0161161, -0.00322767, -0.000119053, -0.000437029),
    20: (0.0, 0.00112379, -0.0013195, 0.000233181, 0.0),
    24: (-0.481032, -0.00338238, 0.00530431, -0.00506693, 0.00165546),
}  # fmt: skip


def rows(d5, d12, d18, d20, d23, d26, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (18.12502, 0.271, 1.90366),  # 1
        (9.48608, 0.951, 1.497),
        (-51.73261, 0.039, None),
        (8.48093, 0.684, 1.603),
        (32.60152, d5, None),  # 5
        (11.5479, 0.136, 1.883),
        (1.86177, 1.024, None),
        (-6.52876, 0.116, 1.816),
        (8.27779, 0.019, None),
        (3.64989, 0.565, 1.92286),  # 10
        (-160.52842, 0.116, 1.804),
        (8.33424, d12, None),
        (0.0, 0.31, None),
        (2.53827, 1.129, 1.618),
        (-3.52574, 0.116, 1.60342),  # 15
        (2.55929, 0.131, None),
        (5.63272, 0.291, 1.804),
        (-6.91459, d18, None),
        (17.88623, 0.116, 1.603),
        (4.0766, d20, None),  # 20
        (3.87454, 0.423, 1.603),
        (-2.76958, 0.097, 1.70154),
        (4.21801, d23, None),
        (3.46585, 0.387, 1.603),
        (-6.75613, 0.107, 1.92286),  # 25
        (-8.05212, d26, None),
        (0.0, 0.277, 1.5168),
        (0.0, d28, None),  # 28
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
