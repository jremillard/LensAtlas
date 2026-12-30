"""Zoom lens, 14 elements, 9.1 to 36 mm, f/2.04 to 2.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d12, d13, d19, d26, d32
    1: (1.0, 28.505, 12.56, 7.123, 1.517, 1.28975),
    2: (18.301, 11.203, 10.025, 6.596, 4.579, 1.290317),
    3: (27.797, 1.708, 1.5, 9.873, 9.828, 1.2899),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -1.4804e-05, -3.2374e-08, 5.5973e-10, -3.8332e-12),
    25: (0.0, -1.0687e-05, 9.9935e-09, -3.8275e-10, 1.6374e-12),
}  # fmt: skip


def rows(d5, d12, d13, d19, d26, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (77.1673, 2.5, 1.84666),  # 1
        (44.5542, 7.2897, 1.618),
        (175.2786, 0.15, None),
        (58.1396, 5.1545, 1.788),
        (217.1676, d5, None),  # 5
        (55.6725, 1.9, 1.7725),
        (12.4573, 8.188, None),
        (-59.8148, 1.3, 1.48749),
        (15.009, 4.1, 1.80518),
        (60.0263, 1.9444, None),  # 10
        (-43.8555, 1.4328, 1.84666),
        (-73.9217, d12, None),
        (0.0, d13, None),
        (63.0119, 2.8541, 1.84666),
        (106.3279, 1.7565, None),  # 15
        (23.37, 3.302, 1.6935),
        (-80.2704, 0.15, None),
        (39.1893, 1.1258, 1.80518),
        (20.1784, d19, None),
        (-14.6859, 1.0353, 1.69895),  # 20
        (-773.673, 3.449, 1.618),
        (-18.5002, 0.15, None),
        (56.1147, 3.6472, 1.618),
        (-29.5271, 0.15, None),
        (90.5592, 1.8358, 1.6935),  # 25
        (541.461, d26, None),
        (0.0, 24.0, 1.51633),
        (0.0, 1.0, None),
        (0.0, 1.57, 1.54771),
        (0.0, 1.0, None),  # 30
        (0.0, 0.8, 1.523),
        (0.0, d32, None),  # 32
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
