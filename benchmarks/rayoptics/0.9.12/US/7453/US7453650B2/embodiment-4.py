"""Zoom lens, 10 elements, 6.903 to 19.49 mm, f/3.5 to 5.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.35  # no value depends on it

POSITIONS = {  # d6, d11, d12, d17, d19
    1: (0.63, 8.49, 4.55, 3.43, 2.74),
    2: (4.64, 4.54, 2.57, 5.62, 2.47),
    3: (8.15, 0.95, 0.42, 7.44, 2.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -6.27251e-05, 4.81767e-06, -2.76647e-07, 8.86129e-09),
    6: (0.0, 2.76467e-05, 4.35667e-06, -2.30756e-07, 7.75216e-09),
    13: (0.0, -1.48421e-05, 3.02417e-05, -1.6509e-06, 1.59641e-07),
    14: (0.0, 0.00045397, 4.70445e-05, -3.48547e-06, 3.17476e-07),
    20: (0.0, 4.00006e-05, -1.9527e-05, 1.789e-06, -6.11181e-08),
}  # fmt: skip


def rows(d6, d11, d12, d17, d19):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (-52.39, 0.84, 1.81186),  # 1
        (10.59, 1.37, None),
        (0.0, 7.39, 1.84666),
        (0.0, 0.16, None),
        (16.43, 2.74, 1.7432),  # 5
        (-14.97, d6, None),
        (-52.98, 0.84, 1.883),
        (32.48, 0.63, None),
        (-17.46, 0.84, 1.883),
        (8.037, 2.14, 1.84666),  # 10
        (-107.0, d11, None),
        (0.0, d12, None),
        (7.537, 2.2, 1.7432),
        (-32.87, 0.21, None),
        (8.885, 2.44, 1.69584),  # 15
        (-46.5, 0.84, 1.84666),
        (4.558, d17, None),
        (190.7, 0.84, 1.84666),
        (24.18, d19, None),
        (11.54, 2.2, 1.497),  # 20
        (-26.42, 2.33, None),
        (0.0, 0.93, 1.54771),
        (0.0, 0.94, None),
        (0.0, 0.53, 1.51633),
        (0.0, 0.58, None),  # 25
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
