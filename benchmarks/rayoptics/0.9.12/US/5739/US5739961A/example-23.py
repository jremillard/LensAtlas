"""Zoom lens, 13 elements, 1 to 12.61 mm, f/1.85 to 2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d13, d20, d27
    1: (0.18, 4.51, 1.53, 0.921097),
    2: (2.71, 1.45, 0.73, 2.250891),
    3: (4.4, 0.28, 1.72, 0.755855),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (5.836e-11, 1.783e-08, 3.974e-08, 3.177e-07, 7.568e-08),
}  # fmt: skip


def rows(d7, d13, d20, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (-22.588, 0.263, 1.84666),  # 1
        (5.415, 1.236, 1.51742),
        (-12.82, 0.043, None),
        (15.531, 0.655, 1.60342),
        (-18.573, 0.043, None),  # 5
        (4.809, 0.879, 1.60342),
        (-1056.154, d7, None),
        (6.484, 0.175, 1.7725),
        (1.119, 0.624, None),
        (-2.148, 0.153, 1.6968),  # 10
        (2.789, 0.043, None),
        (2.45, 0.438, 1.84666),
        (-17.004, d13, None),
        (0.0, 0.328, None),
        (5.73, 0.657, 1.63854),  # 15
        (-5.9, 0.032, None),
        (3.687, 0.701, 1.56732),
        (-42.033, 0.127, None),
        (-4.753, 0.175, 1.69895),
        (6.318, d20, None),  # 20
        (3.747, 0.175, 1.84666),
        (1.883, 0.854, 1.51633),
        (-5.485, 0.032, None),
        (6.441, 0.547, 1.51633),
        (-9.142, 1.095, None),  # 25
        (0.0, 1.095, 1.51633),
        (0.0, d27, None),  # 27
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
