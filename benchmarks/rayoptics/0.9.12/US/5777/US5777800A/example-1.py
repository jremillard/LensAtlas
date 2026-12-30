"""Zoom lens, 6 elements, 39.2 to 106.9 mm, f/3.7 to 10.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (14.65, 7.358672),
    2: (5.9, 37.957218),
    3: (3.3, 62.702176),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (3.2171, -5.8124e-05, -5.7104e-08, -1.6934e-09, -8.8087e-12, 0.0),
    4: (2.4394, 3.2749e-06, 3.6948e-07, -2.1545e-09, 0.0, 0.0),
    8: (-0.042308, 3.2807e-05, 3.1966e-07, -2.9118e-10, -5.8478e-11, 7.9064e-13),
    9: (0.059725, -1.3729e-05, -7.7802e-09, -1.8881e-09, -2.3113e-12, 2.0371e-13),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.2, 1.84666),  # 1
        (108.116, 0.6, None),
        (36.668, 2.0, 1.583),
        (35.932, 7.8, None),
        (40.523, 2.2, 1.8061),  # 5
        (16.433, 4.21, 1.56883),
        (-16.446, d7, None),
        (-213.813, 3.4, 1.497),
        (-89.621, 7.4, None),
        (-11.399, 1.5, 1.713),  # 10
        (-44.635, d11, None),  # 11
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
