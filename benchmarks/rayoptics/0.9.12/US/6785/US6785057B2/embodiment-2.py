"""Zoom lens, 6 elements, 5.84 to 16.05 mm, f/2.9 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d10, d13
    1: (14.2, 6.12, 0.6959044),
    2: (7.11, 10.37, 0.6956493),
    3: (2.85, 17.4, 0.6818477),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-2.897722, -0.0004267753, 1.584805e-05, -2.595439e-07, 1.597127e-09),
    2: (-1.302062, 0.0004537918, 1.219269e-05, 4.610195e-07, -1.312182e-08),
    9: (-0.858221, 0.0009503975, 4.71345e-05, -6.622317e-05, 2.438356e-06),
    10: (-7.084744, 0.007852092, -0.0001797004, -2.113089e-05, -1.514149e-06),
}  # fmt: skip


def rows(d4, d10, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (24.521, 1.0, 1.80348),  # 1
        (4.5009, 2.24, None),
        (8.2926, 1.91, 1.92286),
        (14.3578, d4, None),
        (0.0, 0.4, None),  # 5
        (5.4504, 3.38, 1.6968),
        (-5.4504, 0.56, 1.64769),
        (7.305, 0.2, None),
        (4.9983, 0.95, 1.50869),
        (6.1706, d10, None),  # 10
        (17.4663, 1.87, 1.48749),
        (-31.7154, 3.43, None),
        (0.0, d13, None),  # 13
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
