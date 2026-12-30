"""Zoom lens, 7 elements, 6.6 to 31 mm, f/3.27 to 6.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.33  # no value depends on it

POSITIONS = {  # d2, d6, d12, d14
    1: (1.09, 12.72, 2.03, 4.88),
    2: (7.2, 5.6, 5.1, 6.2),
    3: (13.17, 1.16, 12.7, 5.02),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -4.31307e-05, 4.47328e-07, -1.42154e-08, 7.92701e-11),
    2: (0.0, -3.66261e-05, 1.09806e-06, -3.13291e-08, 2.69041e-10),
    3: (0.0, 0.000262138, 4.61213e-06, -2.80283e-07, 2.5009e-09),
    4: (0.0, -0.000366221, 1.28582e-05, -1.97532e-07, -5.10749e-08),
    8: (0.519, -0.00109678, -1.22542e-05, -3.95552e-06, 2.30119e-07),
    9: (0.0, 0.000194217, 7.31289e-06, -3.40421e-06, 3.05416e-07),
}  # fmt: skip


def rows(d2, d6, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (23.934, 3.07, 1.497),  # 1
        (-42.835, d2, None),
        (-19.839, 1.01, 1.8061),
        (5.567, 1.4, None),
        (9.356, 1.99, 1.92286),  # 5
        (24.062, d6, None),
        (0.0, 1.2, None),
        (5.751, 2.32, 1.66895),
        (-15.27, 0.16, None),
        (13.075, 1.68, 1.72916),  # 10
        (-12.975, 0.73, 1.84666),
        (4.161, d12, None),
        (14.113, 2.3, 1.84666),
        (-213.721, d14, None),
        (0.0, 0.81, 1.54771),  # 15
        (0.0, 0.57, None),
        (0.0, 0.47, 1.51633),
        (0.0, 0.64, None),  # 18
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
