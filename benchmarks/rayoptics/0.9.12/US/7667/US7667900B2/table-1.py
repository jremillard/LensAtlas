"""Zoom lens, 5 elements, 5.5 to 16 mm, f/2.92 to 4.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (15.33691, 6.92749, 1.433253),
    2: (5.9722, 9.66744, 1.433459),
    3: (0.74113, 14.11985, 1.433911),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.7005, 0.00027988, 4.5251e-07, 1.2038e-07, -2.6493e-09),
    7: (69.0, 0.00033103, 6.8125e-05, 9.4193e-07, -2.762e-08),
    10: (-93.7552, 0.0020634, 0.00042137, -1.5158e-05, 6.9094e-06),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (38.5603, 1.0, 1.8361),  # 1
        (4.7895, 1.5652, None),
        (7.6599, 1.6, 1.84666),
        (17.6635, d4, None),
        (4.3651, 1.8, 1.755),  # 5
        (90.0, 0.1175, None),
        (-30.7854, 1.0, 1.82114),
        (8.0018, 0.5302, None),
        (20.7522, 1.1, 1.62263),
        (-21.2884, d10, None),  # 10
        (0.0, 0.6, 1.5168),
        (0.0, 0.4, None),
        (0.0, 0.5, 1.5168),
        (0.0, d14, None),  # 14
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
