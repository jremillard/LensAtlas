"""Zoom lens, 6 elements, 5.97 to 16.88 mm, f/3 to 5.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d11, d17
    1: (13.59112, 5.62414, 1.48448),
    2: (1.99322, 18.01814, 1.48448),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    1: (0.0, 0.0, 0.00025789, -5.31e-06, 1.5362e-07, -1.2803e-09),
    6: (-1.9643, 0.0, -0.00049459, 6.5182e-05, -1.3725e-05, 7.9412e-07),
    8: (0.0, -1.5091e-07, -6.2264e-09, 5.1676e-10, 6.0532e-11, -1.1024e-11),
    12: (15.8196, 0.0, -0.00045173, 1.5226e-05, -6.4204e-07, 5.4372e-09),
}  # fmt: skip


def rows(d4, d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (700.0, 0.8, 1.83481),  # 1
        (6.05258, 2.0, None),
        (8.40507, 2.0, 1.80518),
        (18.20566, d4, None),
        (0.0, 0.4, None),  # 5
        (13.37863, 2.0, 1.7725),
        (-31.77566, 0.0, 10001.0),
        (-31.77566, 0.1, None),
        (8.68131, 2.55, 1.834),
        (-5.31656, 0.9, 1.69895),  # 10
        (4.13273, d11, None),
        (26.07609, 2.0, 1.58313),
        (-13.60898, 0.6, None),
        (0.0, 2.3, 1.54437),
        (0.0, 0.325, None),  # 15
        (0.0, 0.6, 1.51633),
        (0.0, d17, None),  # 17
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
                coefs=[*terms],  # starts with r^2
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
print(json.dumps(out))
