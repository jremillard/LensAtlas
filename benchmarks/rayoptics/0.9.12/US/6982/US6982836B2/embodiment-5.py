"""Zoom lens, 12 elements, 5.94 to 56.6 mm, f/2.8 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d12, d15, d20, d22
    1: (0.92, 22.1, 13.29, 0.8, 6.41),
    2: (12.92, 10.1, 9.54, 4.55, 6.41),
    3: (21.12, 1.9, 12.58, 1.52, 6.41),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-1.0, -1.3404e-05, 1.2644e-06, -2.8995e-08),
    16: (-1.0, -5.6029e-05, 1.0702e-07, -5.1595e-09),
}  # fmt: skip


def rows(d5, d12, d15, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (45.832, 1.4, 1.84666),  # 1
        (27.636, 5.55, 1.497),
        (-178.876, 0.1, None),
        (25.457, 3.68, 1.72916),
        (78.187, d5, None),  # 5
        (42.092, 0.9, 1.883),
        (7.464, 2.73, None),
        (-12.922, 3.29, 1.84666),
        (-5.841, 0.9, 1.883),
        (42.578, 0.35, None),  # 10
        (23.354, 1.93, 1.64769),
        (-35.698, d12, None),
        (12.974, 2.34, 1.43426),
        (-13.742, 0.9, 1.61293),
        (-46.19, d15, None),  # 15
        (16.705, 2.25, 1.58913),
        (-37.252, 5.54, None),
        (14.26, 0.9, 1.84666),
        (6.495, 2.31, 1.51742),
        (22.563, d20, None),  # 20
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
