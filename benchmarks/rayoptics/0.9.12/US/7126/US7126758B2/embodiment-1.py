"""Zoom lens, 18 elements, 17.51 to 82.45 mm, f/3.6 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.88  # no value depends on it

POSITIONS = {  # d5, d14, d18, d21, d24, d26, d31
    1: (2.49, 15.14, 1.0, 1.5, 3.04, 12.33, 35.0),
    2: (13.68, 6.94, 3.2, 5.38, 3.04, 6.24, 43.27),
    3: (29.07, 1.22, 3.6, 9.23, 3.04, 2.0, 48.34),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 9.1164e-06, -4.9659e-08, 1.3037e-10, 0.0),
    28: (0.0, 4.6065e-06, 5.6601e-09, -1.5123e-11, 4.5847e-14),
}  # fmt: skip


def rows(d5, d14, d18, d21, d24, d26, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (119.374, 1.8, 1.84666),  # 1
        (49.289, 7.03, 1.72916),
        (530.863, 0.13, None),
        (44.189, 5.17, 1.7725),
        (123.773, d5, None),  # 5
        (92.506, 0.05, 1.52421),
        (81.956, 1.0, 1.83481),
        (10.675, 5.23, None),
        (-55.217, 1.0, 1.804),
        (29.689, 0.13, None),  # 10
        (17.287, 5.38, 1.6398),
        (-20.368, 0.28, None),
        (-18.241, 1.0, 1.60311),
        (162.287, d14, None),
        (0.0, 0.25, None),  # 15
        (29.99, 1.0, 1.80518),
        (13.243, 3.48, 1.48749),
        (-51.074, d18, None),
        (35.922, 3.6, 1.59551),
        (-19.381, 1.0, 1.8044),  # 20
        (-26.457, d21, None),
        (-31.694, 2.53, 1.7847),
        (-13.486, 1.0, 1.65844),
        (251.469, d24, None),
        (-58.921, 1.0, 1.56384),  # 25
        (44.727, d26, None),
        (47.283, 9.13, 1.58313),
        (-25.454, 0.15, None),
        (50.278, 9.26, 1.497),
        (-20.241, 1.4, 1.84666),  # 30
        (-205.548, d31, None),  # 31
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
