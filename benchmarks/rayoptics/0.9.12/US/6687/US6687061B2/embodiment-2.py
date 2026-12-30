"""Wide-angle lens, 12 elements, 18.5 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.86  # no value depends on it

POSITIONS = {  # object distance, d9, d14
    1: (1e10, 11.162, 6.207),
    2: (150.09, 12.13, 5.24),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.0, 1.287e-05, -5.973e-08, -2.137e-10, -1.626e-12),
    20: (0.0, 3.443e-05, 1.927e-07, -1.022e-10, 0.0),
}  # fmt: skip


def rows(d9, d14):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (28.393, 1.3, 1.7725),  # 1
        (15.126, 5.928, None),
        (29.221, 1.2, 1.804),
        (15.552, 0.2, 1.527),
        (12.841, 5.525, None),  # 5
        (69.931, 3.329, 1.70756),
        (-149.328, 0.2, None),
        (68.952, 1.3, 1.72916),
        (17.461, d9, None),
        (30.018, 5.357, 1.575),  # 10
        (-38.891, 1.2, 1.804),
        (517.706, 0.2, None),
        (26.637, 5.0, 1.54814),
        (-44.991, d14, None),
        (64.626, 3.917, 1.48749),  # 15
        (-16.052, 1.3, 1.84666),
        (-36.852, 5.047, None),
        (203.557, 1.3, 1.85),
        (18.088, 3.485, 1.58636),
        (-47.442, 36.428184, None),  # 20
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
