"""Zoom lens, 8 elements, 36.1 to 68 mm, f/3.6 to 6.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d14
    1: (11.57, 13.011348),
    2: (6.92, 27.737983),
    3: (3.72, 46.853499),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 5.2816e-05, 4.9555e-07, -3.0922e-09, 6.2463e-11),
}  # fmt: skip


def rows(d9, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (37.591, 1.63, 1.744),  # 1
        (100.449, 1.56, None),
        (-21.079, 1.3, 1.83481),
        (-38.056, 0.51, None),
        (-21.057, 6.5, 1.7725),  # 5
        (-21.354, 2.21, None),
        (25.315, 4.26, 1.51742),
        (-10.575, 2.5, 1.80518),
        (-18.319, d9, None),
        (-41.652, 0.5, 1.54814),  # 10
        (-41.652, 2.7, 1.80518),
        (-18.804, 2.86, None),
        (-10.71, 1.2, 1.883),
        (-59.292, d14, None),  # 14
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
