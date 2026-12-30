"""Zoom lens, 5 elements, 39.13 to 87 mm, f/3.6 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9
    1: (8.72, 14.13),
    2: (4.15, 32.9),
    3: (1.49, 57.19),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00033992982, 1.1890545e-06, 4.7529293e-08, -2.5598455e-10),
    2: (0.0, -0.00030307845, 2.9612906e-06, 1.3834532e-08, 0.0),
    3: (0.0, -9.6392728e-05, 1.0985129e-06, -6.0582298e-09, 0.0),
    6: (0.0, 6.3255518e-05, 1.1434083e-08, 4.0663572e-09, 0.0),
}  # fmt: skip


def rows(d5, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (-26.434, 2.0, 1.7495),  # 1
        (-34.072, 4.88, None),
        (44.439, 3.5, 1.51633),
        (-10.041, 1.5, 1.80518),
        (-13.138, d5, None),  # 5
        (1280.856, 3.0, 1.58547),
        (-44.442, 4.74, None),
        (-10.845, 1.5, 1.7725),
        (-117.602, d9, None),  # 9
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
