"""Zoom lens, 7 elements, 3.05 to 7.9 mm, f/0.95 to 1.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 7
EPD = 0.15  # no value depends on it

POSITIONS = {  # d6, d7, d17
    1: (9.688, 7.282, 1.685077),
    2: (2.646, 4.117, 4.853548),
    3: (1.781, 0.548, 8.425874),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 3.194945e-05, 7.946141e-08, -2.655378e-09, -8.293605e-13),
    10: (1.3923914, -0.000378292, 3.873569e-06, -4.943592e-07, 5.139627e-09),
    11: (-123.0699077, 0.0001827596, 1.136667e-05, -4.40429e-07, 5.679432e-09),
}  # fmt: skip


def rows(d6, d7, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (17.707, 1.21, 1.83932),  # 1
        (5.95, 3.68, None),
        (-15.334, 0.65, 1.74678),
        (15.334, 0.52, None),
        (15.668, 2.78, 1.85504),  # 5
        (0.0, d6, None),
        (0.0, d7, None),
        (9.501, 5.01, 1.73234),
        (0.0, 0.71, None),
        (12.352, 2.75, 1.57486),  # 10
        (-32.863, 0.26, None),
        (-39.943, 0.95, 1.85504),
        (9.387, 0.7, None),
        (13.284, 4.16, 1.71615),
        (-13.283, 1.0, None),  # 15
        (0.0, 5.0, 1.51825),
        (0.0, d17, None),  # 17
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
