"""Zoom lens for a digital camera, 5.98-17.3 mm, embodiment 2, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9, d11, d13
    1: (15.444, 5.441, 3.169, 0.999755),
    2: (6.362, 12.869, 1.869, 0.999755),
    3: (1.9, 19.158, 1.869, 0.999755),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000342744, -9.00935e-06, 1.48469e-07, -8.02789e-10),
    2: (-0.685315, 0.000182868, -6.36049e-06, -1.20351e-07, 6.01128e-09),
    6: (-1.354706, 0.000817882, -6.56492e-05, 7.25773e-06, -9.33695e-07),
    7: (-21.516673, 8.94502e-05, -6.59099e-05, 2.36769e-06, -6.44861e-07),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-32.956, 1.37, 1.8061),  # 1
        (6.093, 1.69, None),
        (11.568, 2.25, 1.8052),
        (-187.804, d4, None),
        (0.0, 0.5, None),  # 5
        (4.476, 2.23, 1.6935),
        (-20.538, 0.08, None),
        (8.918, 0.81, 1.8467),
        (3.251, d9, None),
        (19.458, 1.85, 1.5168),  # 10
        (-19.458, d11, None),
        (0.0, 2.0, 1.5168),
        (0.0, d13, None),  # 13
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
