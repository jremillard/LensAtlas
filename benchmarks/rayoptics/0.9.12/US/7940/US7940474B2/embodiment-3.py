"""Zoom lens, 7 elements, 5.04 to 18.3 mm, f/2.83 to 5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d12, d14, d18
    1: (13.2, 4.62, 2.32, 0.414676),
    2: (4.91, 8.52, 3.15, 0.399774),
    3: (1.0, 18.2, 2.8, 0.344667),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00046668, 1.41568e-05, -2.15957e-07, 1.34781e-09),
    2: (-0.462184, -0.000788756, -1.55754e-05, 1.12464e-06, -4.19529e-08),
    6: (-1.0, 0.00030449, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (21.4172, 1.1, 1.858),  # 1
        (4.14907, 2.02568, None),
        (8.20443, 1.64259, 1.92286),
        (15.99, d4, None),
        (0.0, 0.0, None),  # 5
        (5.2306, 1.53654, 1.766),
        (-163.89, 0.25622, None),
        (7.16589, 1.19205, 1.51742),
        (220.228, 0.45, 1.92286),
        (3.8578, 0.56808, None),  # 10
        (18.4079, 0.9971, 1.92286),
        (-35.873, d12, None),
        (16.2882, 1.62219, 1.48745),
        (-40.957, d14, None),
        (0.0, 0.3, 1.51678),  # 15
        (0.0, 0.3, None),
        (0.0, 0.5, 1.51678),
        (0.0, d18, None),  # 18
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
