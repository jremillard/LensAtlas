"""Zoom lens, 12 elements, 5.877 to 61.008 mm, f/2.8 to 3.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.29  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d20, d23
    1: (0.6, 22.66, 4.81, 3.89, 6.17, -0.0106987),
    2: (11.88, 10.06, 2.87, 4.56, 7.94, -0.00996913),
    3: (21.67, 2.09, 0.69, 12.26, 1.77, -0.001433081),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.358, -0.000211486, -1.78509e-06, -1.45368e-08),
    19: (-0.651, -6.76701e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d10, d11, d16, d20, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (53.604, 1.42, 1.84666),  # 1
        (27.497, 5.47, 1.6516),
        (554.374, 0.09, None),
        (25.359, 3.19, 1.72916),
        (67.717, d5, None),  # 5
        (38.745, 0.95, 1.816),
        (7.357, 5.51, None),
        (-26.317, 0.73, 1.51742),
        (9.26, 2.74, 1.84666),
        (35.535, d10, None),  # 10
        (0.0, d11, None),
        (9.386, 3.37, 1.6935),
        (-42.113, 0.1, None),
        (12.263, 1.8, 1.72342),
        (353.462, 0.77, 1.84666),  # 15
        (6.3, d16, None),
        (-10.184, 0.9, 1.80518),
        (-13.515, 0.1, None),
        (13.351, 2.63, 1.58913),
        (-18.066, d20, None),  # 20
        (0.0, 3.5, 1.51633),
        (0.0, 1.0, None),
        (0.0, d23, None),  # 23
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
