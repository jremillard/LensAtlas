"""Wide-angle lens, 11 elements, 18.5 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.87  # no value depends on it

POSITIONS = {  # object distance, d8, d13
    1: (1e10, 11.428, 7.385),
    2: (162.69, 12.34, 6.48),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.0, 9.35e-06, -5.683e-09, -1.503e-11, -3.274e-14),
    20: (0.0, 2.971e-05, 1.32e-07, -7.775e-11, 0.0),
}  # fmt: skip


def rows(d8, d13):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (38.017, 1.3, 1.7725),  # 1
        (17.129, 3.986, None),
        (29.675, 1.4, 1.804),
        (16.14, 4.978, None),
        (32.243, 3.262, 1.70154),  # 5
        (155.305, 0.268, None),
        (179.131, 1.3, 1.6968),
        (15.708, d8, None),
        (36.669, 7.0, 1.62004),
        (-22.793, 1.5, 1.804),  # 10
        (-610.631, 0.2, None),
        (24.696, 5.0, 1.51742),
        (-42.53, d13, None),
        (43.829, 4.102, 1.48749),
        (-16.217, 1.4, 1.84666),  # 15
        (-40.453, 3.908, None),
        (496.045, 1.3, 1.834),
        (24.654, 0.281, None),
        (30.148, 3.454, 1.58636),
        (-38.396, 36.400741, None),  # 20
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
