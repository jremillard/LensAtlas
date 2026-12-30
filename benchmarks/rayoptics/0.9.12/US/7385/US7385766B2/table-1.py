"""Zoom lens, 12 elements, 1 to 14.1 mm, f/2.86 to 4.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d17, d24
    1: (0.169, 7.929, 1.44, 1.635, 0.15166),
    2: (3.172, 3.619, 0.901, 2.765, 0.166699),
    3: (6.61, 0.488, 1.789, 2.051, 0.492211),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -0.00822452, 0.000406029, 0.000755149, -0.00170743),
    20: (0.0, -0.00414312, -0.0041183, 0.00343414, -0.00100723),
}  # fmt: skip


def rows(d5, d11, d14, d17, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (12.3535, 0.272, 1.90366),  # 1
        (6.6271, 0.956, 1.497),
        (-68.6237, 0.038, None),
        (6.2777, 0.798, 1.603),
        (33.5232, d5, None),  # 5
        (33.5232, 0.113, 1.883),
        (1.9369, 0.744, None),
        (-5.588, 0.131, 1.755),
        (5.9909, 0.188, None),
        (4.3925, 0.349, 1.94596),  # 10
        (27.3383, d11, None),
        (0.0, 0.225, None),
        (4.5071, 0.197, 1.58313),
        (79.4707, d14, None),
        (25.1784, 0.28, 1.6968),  # 15
        (-1.9802, 0.075, 1.7552),
        (-4.1042, d17, None),
        (23.4952, 0.094, 1.883),
        (2.8167, 0.282, None),
        (3.0357, 0.563, 1.8208),  # 20
        (-2.1723, 0.094, 1.76182),
        (-16.5286, 1.668, None),
        (0.0, 0.391, 1.5168),
        (0.0, d24, None),  # 24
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
