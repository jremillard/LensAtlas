"""Zoom lens, 13 elements, 5.93 to 58.25 mm, f/3.33 to 5.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d10, d14, d19, d22, d24
    1: (0.52, 13.77, 8.65, 0.61, 3.8, 8.71),
    2: (10.75, 3.68, 1.17, 4.1, 5.21, 11.28),
    3: (17.93, 0.51, 0.99, 7.05, 11.91, 1.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -1.76939e-05, 1.02257e-07, -4.28415e-10, -2.96963e-11),
    5: (0.0, 3.87596e-06, 3.06743e-07, -5.34413e-09, 5.29943e-12),
    7: (0.0, -0.000692555, -3.29478e-06, -2.53249e-09, -2.34006e-08),
    15: (0.0, -0.000130651, 1.26048e-06, -2.17108e-08, -8.42116e-13),
    16: (0.0, 0.000123948, 1.55067e-06, -1.91419e-08, 2.70402e-12),
    24: (0.0, 0.000103984, -5.6043e-07, -1.90947e-08, 4.68567e-10),
}  # fmt: skip


def rows(d5, d10, d14, d19, d22, d24):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (10000.0, 1.22, 1.84666),  # 1
        (54.315, 2.28, 1.48749),
        (-168.262, 0.15, None),
        (17.458, 3.92, 1.51633),
        (-80.401, d5, None),  # 5
        (-41.373, 0.85, 1.7432),
        (5.913, 2.74, None),
        (-18.988, 0.63, 1.6968),
        (-2001.711, 1.44, 1.92286),
        (-32.133, d10, None),  # 10
        (0.0, 0.98, None),
        (119.255, 1.27, 1.6668),
        (-37.684, 11.0, None),
        (0.0, d14, None),
        (11.075, 4.48, 1.497),  # 15
        (-12.821, 0.15, None),
        (-48.898, 0.75, 1.883),
        (22.8, 1.79, 1.6727),
        (-1864.706, d19, None),
        (14.504, 3.12, 1.497),  # 20
        (-24.9, 0.7, 1.90366),
        (12.079, d22, None),
        (20.827, 2.71, 1.58313),
        (-21.022, d24, None),
        (0.0, 0.85, 1.54771),  # 25
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.6, None),  # 28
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
