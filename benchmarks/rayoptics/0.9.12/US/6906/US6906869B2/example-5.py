"""Zoom lens, 8 elements, 29.007 to 101.535 mm, f/4.96 to 13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (13.26, 6.485697),
    2: (5.7, 31.664372),
    3: (1.63, 79.122247),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 4.98676e-05, 2.77166e-07, -1.09047e-08, 8.59224e-11),
    10: (-11.373, 1.12656e-05, 8.2017e-08, 1.04489e-08, -4.67672e-11),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-16.974, 2.0, 1.804),  # 1
        (11.536, 4.04, 1.70154),
        (-85.814, 0.2, None),
        (16.721, 1.5, 1.69895),
        (10.591, 3.65, 1.48749),  # 5
        (-171.561, 1.44, None),
        (24.827, 3.32, 1.58313),
        (-21.646, 1.0, None),
        (0.0, d9, None),
        (-31.693, 1.9, 1.52542),  # 10
        (-34.642, 0.2, None),
        (-52.288, 2.2, 1.6398),
        (-26.183, 4.6, None),
        (-10.58, 1.6, 1.741),
        (-68.737, d15, None),  # 15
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
