"""Zoom lens, 8 elements, 28.989 to 108.458 mm, f/4.96 to 13.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d16
    1: (13.31, 6.738931),
    2: (5.5, 33.300581),
    3: (1.44, 84.948755),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -1.80046e-05, -5.2145e-07, 1.0058e-09, -1.30988e-11),
    9: (0.0, 8.77645e-05, -8.79279e-07, -6.49028e-09, 3.37692e-10),
    11: (-85.165, -8.18399e-05, 1.85051e-06, -1.224104e-08, 7.9555e-11),
}  # fmt: skip


def rows(d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-16.301, 1.94, 1.788),  # 1
        (-100.083, 0.2, None),
        (29.651, 2.17, 1.72151),
        (-130957.022, 0.95, None),
        (-31.083, 1.2, 1.79952),  # 5
        (19.44, 3.46, 1.48749),
        (-19.44, 0.2, None),
        (15.317, 4.7, 1.497),
        (-18.249, 1.0, None),
        (0.0, d10, None),  # 10
        (-40.0064, 2.0, 1.58423),
        (-36.8826, 0.2, None),
        (-65.4235, 2.3, 1.6398),
        (-26.036, 3.75, None),
        (-10.5, 1.6, 1.741),  # 15
        (-155.5367, d16, None),  # 16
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
