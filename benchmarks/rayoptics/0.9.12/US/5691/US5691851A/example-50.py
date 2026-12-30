"""Zoom lens, 14 elements, 29.01 to 131 mm, f/2.87 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d12, d18, d25
    1: (10.5, 2.0, 3.48, 13.93, 6.787092),
    2: (5.38, 8.53, 2.75, 6.13, 29.97176),
    3: (1.98, 15.23, 1.01, 1.03, 71.03483),
}

ASPHERES = {  # surface: K, A4, A6
    15: (-8.849, 1.929e-06, 3.133e-08),
}  # fmt: skip


def rows(d4, d9, d12, d18, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (-84.87, 1.3, 1.69679),  # 1
        (25.87, 1.2, None),
        (41.75, 2.2, 1.80518),
        (76.84, d4, None),
        (43.26, 1.0, 1.84665),  # 5
        (24.61, 3.6, 1.48749),
        (-105.99, 0.12, None),
        (24.83, 4.5, 1.48749),
        (-42.42, d9, None),
        (-19.62, 0.8, 1.69679),  # 10
        (20.71, 2.5, 1.84665),
        (-520.66, d12, None),
        (0.0, 1.1, None),
        (51.22, 2.6, 1.48749),
        (-32.83, 0.15, None),  # 15
        (136.53, 0.8, 1.84665),
        (17.86, 4.0, 1.58312),
        (-23.72, d18, None),
        (-327.69, 2.8, 1.84665),
        (-36.41, 0.3, None),  # 20
        (-54.64, 1.2, 1.80609),
        (75.63, 3.8, None),
        (-22.99, 1.3, 1.77249),
        (54.69, 2.1, 1.84665),
        (160.01, d25, None),  # 25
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
