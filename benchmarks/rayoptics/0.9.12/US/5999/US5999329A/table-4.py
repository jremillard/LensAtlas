"""Zoom lens, 6 elements, 6.15 to 23.5 mm, f/3.98 to 7.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 7
EPD = 0.31  # no value depends on it

POSITIONS = {  # d2, d6, d11, d15
    1: (11.3727, 0.3, 1.9329, 1.0),
    2: (6.0114, 0.4643, 7.1298, 1.0),
    3: (1.35, 1.328, 10.9277, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.000234607, 2.12045e-05, -8.14995e-06, 4.61674e-07),
    12: (0.0, -0.00148844, -0.000362969, 2.75344e-05, -1.4769e-06),
}  # fmt: skip


def rows(d2, d6, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (38.8343, 0.8, 1.59142),  # 1
        (5.0332, d2, None),
        (8.5815, 1.1, 1.76078),
        (-20.4841, 0.1, None),
        (3.3532, 1.3, 1.48914),  # 5
        (13.0565, d6, None),
        (0.0, 1.0, None),
        (-24.8985, 0.8, 1.85504),
        (2.3282, 1.316, None),
        (5.139, 1.229, 1.51872),  # 10
        (-42.5979, d11, None),
        (-9.7004, 2.2, 1.75457),
        (-4.4607, 0.5, None),
        (0.0, 3.05, 1.51872),
        (0.0, d15, None),  # 15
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
