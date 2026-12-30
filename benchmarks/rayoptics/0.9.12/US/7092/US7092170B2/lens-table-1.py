"""Zoom lens, 7 elements, 8.072 to 23.273 mm, f/2.87 to 5.16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.4  # no value depends on it

POSITIONS = {  # d4, d12, d14
    1: (18.51, 6.11, 4.17),
    2: (8.96, 12.81, 3.4),
    3: (1.99, 22.97, 3.83),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.694, 3.79934e-06, 3.02207e-12, 4.80234e-12, -4.18324e-11),
    6: (7.272, -0.000506557, -1.23961e-05, -1.87104e-09, -1.87517e-08),
    7: (-43.291, -0.000256756, -4.98807e-06, 7.55902e-08, -8.45234e-09),
    12: (0.0, 0.000168492, -2.27448e-06, 1.41768e-06, -6.47233e-08),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.5, 1.77377),  # 1
        (7.265, 2.63, None),
        (12.816, 2.2, 1.80518),
        (39.5, d4, None),
        (0.0, 0.8, None),  # 5
        (14.805, 1.82, 1.7433),
        (-42.582, 0.08, None),
        (5.519, 2.52, 1.51633),
        (16.682, 0.65, 1.80518),
        (4.631, 1.25, None),  # 10
        (1148.788, 1.38, 1.51633),
        (-31.519, d12, None),
        (42.164, 2.01, 1.744),
        (-33.209, d14, None),
        (0.0, 0.95, 1.54771),  # 15
        (0.0, 0.55, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.8, None),  # 18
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
