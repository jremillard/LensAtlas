"""Projection zoom lens, 15 elements, 34.01 to 61.37 mm, f/2.02 to 2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d11, d14, d17, d25, d31
    1: (37.85, 22.24, 5.06, 1.5, 1.0, 7.096242),
    2: (13.91, 17.8, 8.19, 5.08, 22.68, 6.745078),
    3: (3.7, 3.72, 7.61, 15.87, 36.75, 6.320611),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -4.549e-06, 6.345e-09, -6.794e-12, -3.129e-14, -5.614e-18),
    4: (0.0, -1.11e-05, -1.642e-09, 6.919e-12, -1.195e-13, 9.148e-17),
}  # fmt: skip


def rows(d9, d11, d14, d17, d25, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (32.17, 7.0, 1.8118),  # 1
        (21.78, 8.64, None),
        (110.05, 2.5, 1.5852),
        (36.17, 8.88, None),
        (-35.74, 1.8, 1.489),  # 5
        (2311.56, 3.39, 1.8118),
        (-84.96, 3.02, None),
        (-192.83, 2.86, 1.732),
        (-74.43, d9, None),
        (53.94, 4.45, 1.4983),  # 10
        (675.65, d11, None),
        (52.32, 3.66, 1.8118),
        (339.26, 5.0, None),
        (0.0, d14, None),
        (-2377.11, 1.5, 1.7038),  # 15
        (25.85, 5.66, 1.5181),
        (-242.66308, d17, None),
        (39.61, 7.47, 1.5181),
        (-73.31, 1.0, 1.6771),
        (30.82, 6.65, None),  # 20
        (-21.62, 1.35, 1.7249),
        (86.31, 8.35, 1.489),
        (-27.32, 0.5, None),
        (125.75, 7.61, 1.4983),
        (-40.94, d25, None),  # 25
        (81.05, 4.56, 1.8155),
        (-408.82, 1.5, None),
        (0.0, 31.74, 1.5163),
        (0.0, 7.5, 1.5163),
        (0.0, 19.5, 1.8052),  # 30
        (0.0, d31, None),  # 31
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
