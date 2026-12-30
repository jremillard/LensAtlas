"""Zoom lens, 5 elements, 30.9 to 72.82 mm, f/4.87 to 7.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d10
    1: (2.219, 7.494, 8.69),
    2: (4.211, 5.502, 13.74),
    3: (5.94, 3.773, 19.9),
    4: (7.432, 2.281, 27.44),
    5: (8.713, 1.0, 36.68),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    8: (-1.07394, 5.5158e-05, 9.3444e-06, -6.9206e-07, 2.4416e-08, -4.2091e-10, 2.7688e-12, 0.0, 0.0),
    9: (-0.23112, 0.00016177, 3.10329e-06, -2.2765e-07, 7.9975e-09, -1.4109e-10, 6.14e-13, 1.2934e-14, -1.2741e-16),
}  # fmt: skip


def rows(d4, d8, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (10.957, 3.26, 1.606),  # 1
        (-56.759, 1.0, 1.762),
        (19.858, 4.0, None),
        (0.0, d4, None),
        (-7.718, 1.0, 1.497),  # 5
        (-12.647, 0.25, None),
        (25.924, 4.474, 1.502),
        (-10.179, d8, None),
        (-10.213, 1.7, 1.586),
        (207.317, d10, None),  # 10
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
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
print(json.dumps(out))
