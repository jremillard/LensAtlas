"""Zoom lens, 12 elements, 4.8 to 47.99 mm, f/1.85 to 2.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d13, d20, d23, d25
    1: (0.6, 15.56, 3.51, 3.62, 1.988239),
    2: (7.99, 8.17, 1.76, 5.38, 1.980592),
    3: (15.37, 0.79, 6.21, 0.93, 1.992886),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-1.06835, 5.1448e-05, 3.21192e-07, 4.22231e-09, -2.91408e-10),
}  # fmt: skip


def rows(d5, d13, d20, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (44.565, 1.1, 1.84666),  # 1
        (20.908, 4.4, 1.60311),
        (-172.605, 0.18, None),
        (18.059, 2.65, 1.7725),
        (50.525, d5, None),  # 5
        (25.959, 0.6, 2.095),
        (6.354, 2.15, None),
        (-12.433, 0.65, 1.65844),
        (14.645, 1.0, None),
        (13.771, 2.25, 1.80518),  # 10
        (-10.342, 0.08, None),
        (-9.193, 0.65, 1.7725),
        (-327.886, d13, None),
        (7.636, 2.35, 1.6935),
        (-90.047, 1.26, None),  # 15
        (0.0, 2.2, None),
        (44.405, 0.65, 1.84666),
        (6.208, 0.6, None),
        (18.775, 1.3, 1.60311),
        (-39.915, d20, None),  # 20
        (9.078, 2.7, 1.72),
        (-10.476, 0.55, 1.84666),
        (-42.769, d23, None),
        (0.0, 2.4, 1.51633),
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
