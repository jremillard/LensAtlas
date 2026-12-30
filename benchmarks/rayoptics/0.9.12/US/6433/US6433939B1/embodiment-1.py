"""Zoom lens, 9 elements, 29 to 120 mm, f/3.8 to 12.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (2.29, 13.01, 8.274291),
    2: (9.57, 7.1, 26.642988),
    3: (22.29, 1.91, 82.490751),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 5.762e-05, -7.034e-08, 1.383e-09),
    13: (0.0, 5.776e-05, -5.696e-08, 3.428e-09),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-65.396, 1.5, 1.846),  # 1
        (-129.762, 0.1, None),
        (209.037, 2.4, 1.6),
        (-58.221, d4, None),
        (-18.907, 1.51, 1.83481),  # 5
        (12.706, 4.94, 1.79808),
        (-99.121, 0.35, None),
        (19.932, 4.13, 1.48749),
        (-11.217, 2.0, 1.84666),
        (-59.077, 1.19, None),  # 10
        (51.75, 2.83, 1.73077),
        (-16.95, d12, None),
        (-68.356, 2.85, 1.58547),
        (-24.87, 3.98, None),
        (-10.899, 1.4, 1.69),  # 15
        (185.621, d16, None),  # 16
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
