"""Zoom lens, 15 elements, 20.6 to 34.27 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d12, d18, d27
    1: (19.1, 2.15, 5.9, 39.703739),
    2: (8.59, 4.63, 3.42, 44.897886),
    3: (2.57, 7.11, 0.94, 50.08308),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 6.36045e-06, -2.58667e-10, 2.8602e-13, 4.22784e-15),
}  # fmt: skip


def rows(d7, d12, d18, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (62.0, 2.2, 1.7725),  # 1
        (19.719, 11.0, None),
        (-160.795, 3.0, 1.61293),
        (-91.758, 3.6, None),
        (-51.064, 1.6, 1.883),  # 5
        (85.28, 3.5, 1.84666),
        (-114.765, d7, None),
        (84.439, 1.2, 1.84666),
        (27.478, 4.65, 1.6516),
        (-51.499, 0.15, None),  # 10
        (24.468, 3.14, 1.6516),
        (119.825, d12, None),
        (0.0, 1.5, None),
        (-68.773, 1.1, 1.816),
        (45.327, 2.15, None),  # 15
        (-43.961, 1.1, 1.6968),
        (23.936, 4.1, 1.80518),
        (-67.829, d18, None),
        (94.338, 3.0, 1.51633),
        (-166.021, 0.13, None),  # 20
        (63.134, 2.0, 1.76182),
        (38.688, 1.93, None),
        (1111.903, 3.8, 1.6968),
        (-38.361, 0.2, None),
        (248.146, 7.5, 1.6516),  # 25
        (-17.633, 1.4, 1.84666),
        (-55.85, d27, None),  # 27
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
