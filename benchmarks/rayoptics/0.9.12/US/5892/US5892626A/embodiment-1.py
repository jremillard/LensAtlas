"""Zoom lens, 14 elements, 22.5 to 215 mm, f/4.6 to 7.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d23, d27
    1: (1.717, 19.123, 7.257, 1.642, 21.003733),
    2: (24.13, 8.367, 1.491, 2.757, 44.190142),
    3: (41.976, 0.7, 0.3, 1.843, 68.81516),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 2.4332e-06, 5.7078e-08, -9.4297e-10, 6.0023e-12, -1.1892e-14),
    19: (0.0, -3.1582e-05, 2.413e-07, 3.0837e-10, -2.0857e-11, 3.2724e-13),
    20: (0.0, 5.7423e-05, 4.7102e-07, 1.819e-09, 4.4363e-11, 1.1794e-12),
    24: (0.0, -4.7924e-05, -6.3526e-07, -7.0042e-09, 1.3014e-11, -2.0401e-13),
    25: (0.0, -2.6464e-05, -5.8484e-07, -2.1942e-09, -5.4208e-11, 2.3108e-13),
}  # fmt: skip


def rows(d5, d13, d20, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (71.859, 0.882, 1.8335),  # 1
        (55.572, 7.736, 1.4931),
        (-2271.798, 0.1, None),
        (46.472, 4.844, 1.4931),
        (115.339, d5, None),  # 5
        (45.349, 0.8, 1.7725),
        (13.212, 5.421, None),
        (-47.823, 0.8, 1.7725),
        (98.4, 0.135, None),
        (20.531, 2.553, 1.8335),  # 10
        (188.17, 1.642, None),
        (-24.922, 0.8, 1.7545),
        (79.319, d13, None),
        (0.0, 0.8, None),
        (12.726, 5.074, 1.4931),  # 15
        (-37.243, 0.1, None),
        (15.914, 3.245, 1.4931),
        (42.775, 1.518, None),
        (-22.329, 2.846, 1.834),
        (148.898, d20, None),  # 20
        (34.202, 5.317, 1.48749),
        (-20.709, 4.362, 1.8335),
        (-27.977, d23, None),
        (-36.504, 1.562, 1.84666),
        (-22.896, 0.362, None),  # 25
        (-16.087, 0.8, 1.7545),
        (-51.853, d27, None),  # 27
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
