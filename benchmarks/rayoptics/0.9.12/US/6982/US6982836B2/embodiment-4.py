"""Zoom lens, 12 elements, 5.9 to 56 mm, f/2.8 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d12, d15, d20, d22
    1: (0.8, 21.95, 13.35, 0.8, 4.78),
    2: (12.76, 9.99, 9.6, 4.55, 4.78),
    3: (20.85, 1.9, 12.58, 1.57, 4.78),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.0, -2.1522e-05, 2.737e-06, -1.0386e-07, 1.2934e-09),
    13: (-1.0, 1.6698e-05, 1.8372e-06, -7.8848e-08, 0.0),
    16: (-1.0, -6.7316e-05, 2.2243e-07, -8.8158e-09, 0.0),
}  # fmt: skip


def rows(d5, d12, d15, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (47.995, 1.4, 1.84666),  # 1
        (27.499, 5.63, 1.497),
        (-161.69, 0.1, None),
        (24.837, 3.78, 1.734),
        (77.075, d5, None),  # 5
        (31.831, 1.0, 1.8502),
        (6.775, 2.89, None),
        (-11.859, 2.2, 1.80518),
        (-6.102, 0.9, 1.883),
        (20.915, 0.1, None),  # 10
        (16.679, 2.21, 1.76182),
        (-25.563, d12, None),
        (12.749, 2.45, 1.43426),
        (-10.865, 1.0, 1.61293),
        (-36.389, d15, None),  # 15
        (16.36, 2.82, 1.58913),
        (-37.266, 6.13, None),
        (16.567, 1.0, 1.84666),
        (6.888, 3.0, 1.51742),
        (30.611, d20, None),  # 20
        (0.0, 1.7, 1.51633),
        (0.0, d22, None),  # 22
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
