"""Wide-angle lens with rear focus, 5 elements, 14.21 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.71  # no value depends on it

POSITIONS = {  # object distance, d5, d12
    1: (1e10, 5.0, 21.62),
    2: (99.92, 4.315, 23.48),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.107e-05, -1.744e-07, 4.806e-10, -3.894e-13),
    2: (-0.356, 5.54e-06, -1.066e-07, -2.619e-09, 0.0),
    9: (0.0, -5.265e-05, 1.66e-07, -1.253e-10, -1.523e-11),
    10: (0.704, 7.38e-05, 1.867e-07, 1.317e-09, -3.892e-12),
}  # fmt: skip


def rows(d5, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (45.037, 1.8, 1.68965),  # 1
        (10.366, 16.339, None),
        (26.582, 3.434, 1.883),
        (-213.405, 9.361, None),
        (0.0, d5, None),  # 5
        (-15.396, 1.5, 1.71736),
        (28.284, 3.4, 1.72916),
        (-28.284, 0.1, None),
        (30.297, 5.0, 1.497),
        (-15.371, 0.0, None),  # 10
        (0.0, 2.45, 1.51633),
        (0.0, d12, None),  # 12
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
out["bf"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m"] = magnification(lens)
print(json.dumps(out))
