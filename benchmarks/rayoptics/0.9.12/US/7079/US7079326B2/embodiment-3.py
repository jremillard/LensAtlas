"""Zoom lens, 8 elements, 5.97 to 16.88 mm, f/2.75 to 4.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d14, d16, d18
    1: (20.787, 2.251, 3.412, 0.9675802),
    2: (8.684, 7.135, 3.302, 0.9734772),
    3: (1.501, 15.268, 3.1, 0.9899988),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.000282506, -5.09455e-06, 4.2136e-07, -2.45536e-08, 6.13289e-10, -1.81872e-12, -2.00488e-13, 2.67509e-15),
    8: (0.0, -7.51881e-05, -7.69572e-07, 8.48299e-09, -8.02058e-11, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 8.13495e-07, 7.17205e-08, -8.19604e-09, 3.04697e-08, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 0.000342223, 8.05437e-06, -8.19604e-09, 3.04697e-08, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -9.84535e-05, 4.84064e-06, -1.99016e-07, 3.43781e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (20.625, 1.78, 1.7725),  # 1
        (7.896, 3.5, None),
        (-257.596, 1.66, 1.53048),
        (9.38, 2.79, None),
        (17.958, 2.21, 1.71736),  # 5
        (4031.046, d6, None),
        (0.0, 1.0, None),
        (8.784, 1.8, 1.7433),
        (31.431, 1.0, None),
        (12.803, 3.44, 1.84666),  # 10
        (4.614, 3.76, 1.48749),
        (10.17, 0.31, None),
        (9.785, 1.92, 1.53048),
        (55.076, d14, None),
        (31.377, 2.1, 1.53048),  # 15
        (-61.392, d16, None),
        (0.0, 3.33, 1.5168),
        (0.0, d18, None),  # 18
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
