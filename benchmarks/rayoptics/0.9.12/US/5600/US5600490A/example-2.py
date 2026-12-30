"""Zoom projection lens, 12 elements, 332.28 to 537.93 mm, f/3.9 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d23, d25
    1: (18.63, 86.96, 5.0, 390.0541),
    2: (22.45, 39.24, 48.9, 390.0277),
    3: (27.33, 2.59, 80.68, 389.9544),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.30839, 1.51254e-09, -3.23557e-12, 8.35699e-17),
    7: (0.482669, 6.94841e-08, 8.89238e-12, -4.1072e-15),
    23: (2.1527, 3.11381e-08, 1.08856e-12, -2.10636e-17),
}  # fmt: skip


def rows(d6, d12, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (141.662, 6.5, 1.64769),  # 1
        (102.228, 0.04, None),
        (102.234, 30.74, 1.497),
        (-627.594, 0.2, None),
        (103.661, 7.15, 1.48749),  # 5
        (134.867, d6, None),
        (127.896, 4.0, 1.60311),
        (57.906, 25.31, None),
        (-98.662, 4.0, 1.6968),
        (251.551, 1.17, None),  # 10
        (158.777, 9.5, 1.80518),
        (2311.826, d12, None),
        (0.0, 1.0, None),
        (220.057, 7.44, 1.62299),
        (1771.463, 11.02, None),  # 15
        (-103.691, 4.5, 1.59551),
        (-138.362, 42.87, None),
        (-1475.218, 4.8, 1.68893),
        (229.497, 4.39, None),
        (810.349, 11.66, 1.48749),  # 20
        (-194.378, 0.2, None),
        (302.259, 16.71, 1.48749),
        (-189.87, d23, None),
        (0.0, 15.0, 1.51633),
        (0.0, d25, None),  # 25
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
