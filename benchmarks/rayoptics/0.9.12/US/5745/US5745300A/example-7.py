"""Zoom lens, 25 elements, 8.67 to 152.6 mm, f/1.64 to 2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 30
EPD = 0.43  # no value depends on it

POSITIONS = {  # d15, d22, d29, d46
    1: (0.57, 137.67, 1.2, 7.006097),
    2: (58.63, 64.82, 15.97, 7.011595),
    3: (90.07, 1.45, 47.91, 7.04518),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -7.604e-08, 6.623e-12, 2.369e-15),
    9: (0.0, 3.034e-08, -1.021e-11, -1.263e-15),
}  # fmt: skip


def rows(d15, d22, d29, d46):
    """Surfaces 1 to 46: radius (0 is flat), thickness, index."""
    return [
        (686.89, 4.33, 1.60311),  # 1
        (311.91, 15.14, None),
        (-176.42, 3.97, 1.7725),
        (151.18, 1.14, None),
        (139.38, 28.05, 1.589),  # 5
        (-141.29, 0.2, None),
        (437.83, 3.62, 1.7552),
        (64.78, 13.45, 1.50137),
        (206.48, 21.17, None),
        (136.07, 14.06, 1.48749),  # 10
        (-482.39, 0.2, None),
        (195.6, 11.32, 1.48749),
        (-384.31, 0.2, None),
        (125.69, 10.27, 1.48749),
        (701.45, d15, None),  # 15
        (82.78, 1.93, 1.7725),
        (34.07, 7.88, None),
        (-2455.33, 1.76, 1.7725),
        (69.79, 9.99, None),
        (-37.82, 1.76, 1.7725),  # 20
        (403.4, 5.05, 1.92286),
        (-76.16, d22, None),
        (-624.33, 7.15, 1.48749),
        (-59.41, 0.24, None),
        (307.56, 9.98, 1.64),  # 25
        (-55.32, 1.93, 1.80518),
        (-171.99, 0.24, None),
        (62.79, 8.2, 1.48749),
        (-753.98, d29, None),
        (0.0, 4.78, None),  # 30
        (-40.3, 1.12, 1.6516),
        (28.91, 3.91, 1.69895),
        (57.54, 7.68, None),
        (-34.97, 1.2, 1.64),
        (-2819.61, 7.0, 1.68893),  # 35
        (-32.02, 27.27, None),
        (118.25, 9.89, 1.48749),
        (-33.37, 1.76, 1.7552),
        (-44.42, 0.16, None),
        (205.06, 1.52, 1.7552),  # 40
        (31.65, 7.84, 1.51118),
        (-322.67, 0.88, None),
        (51.05, 4.65, 1.48749),
        (0.0, 6.65, None),
        (0.0, 55.5, 1.51633),  # 45
        (0.0, d46, None),  # 46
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
