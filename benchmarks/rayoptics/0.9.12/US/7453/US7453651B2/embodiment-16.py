"""Zoom lens, 6 elements, 6.23 to 17.71 mm, f/2.85 to 5.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d10, d12, d16
    1: (13.88, 8.69, 0.69, 0.483936),
    2: (6.21, 10.43, 2.57, 0.474432),
    3: (1.78, 12.36, 6.5, 0.450491),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.000664606, -5.502e-05, 2.52946e-06, -5.9227e-08, 5.46475e-10),
    2: (0.0, 0.000225478, -6.75473e-05, 3.87724e-07, 9.67723e-08, -4.8419e-09),
    5: (0.0, -0.000569565, 4.73935e-06, -1.50191e-06, 0.0, 0.0),
    6: (0.0, 0.000686601, -2.49386e-06, -1.00973e-06, 0.0, 0.0),
    11: (0.0, -0.0032576, -0.000404336, 5.41499e-05, -3.60383e-06, 4.51093e-08),
    12: (0.0, -0.00346189, -0.000109018, 1.73862e-05, -1.08208e-06, 1.80298e-08),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (73.866, 0.77, 1.80139),  # 1
        (5.133, 2.47, None),
        (9.506, 1.3, 1.92286),
        (16.473, d4, None),
        (7.179, 1.62, 1.5924),  # 5
        (-11.033, 0.74, None),
        (-143.541, 0.76, 1.80518),
        (10.556, 1.42, None),
        (-14.646, 1.06, 1.48749),
        (-6.107, d10, None),  # 10
        (-19.613, 1.2, 1.60717),
        (-100.844, d12, None),
        (0.0, 0.64, 1.54892),
        (0.0, 0.64, None),
        (0.0, 0.64, 1.5168),  # 15
        (0.0, d16, None),  # 16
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
