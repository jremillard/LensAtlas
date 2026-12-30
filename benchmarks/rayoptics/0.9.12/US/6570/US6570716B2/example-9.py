"""Zoom lens, 8 elements, 29.019 to 101.492 mm, f/4.96 to 12.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d16
    1: (13.15, 6.552842),
    2: (5.6, 31.722166),
    3: (1.74, 76.706494),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -2.18073e-05, -4.94959e-07, -3.35535e-10, -5.46022e-12),
    9: (0.0, 8.07402e-05, -1.15155e-06, 8.49111e-09, 3.08144e-11),
    11: (-116.957, -7.11936e-05, 1.77682e-06, -1.31526e-08, 8.4803e-11),
}  # fmt: skip


def rows(d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-16.529, 2.5, 1.788),  # 1
        (-371.916, 0.2, None),
        (23.006, 2.28, 1.6668),
        (1092733.714, 0.71, None),
        (-36.507, 1.2, 1.8061),  # 5
        (19.717, 3.46, 1.497),
        (-21.069, 0.2, None),
        (15.991, 4.77, 1.51633),
        (-20.058, 1.0, None),
        (0.0, d10, None),  # 10
        (-46.074, 2.0, 1.58423),
        (-37.156, 0.2, None),
        (-59.125, 2.3, 1.58144),
        (-27.91, 3.91, None),
        (-10.5, 1.6, 1.741),  # 15
        (-116.877, d16, None),  # 16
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
