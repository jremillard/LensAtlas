"""Zoom lens, 23 elements, 19.619 to 87.894 mm, f/2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 0.98  # no value depends on it

POSITIONS = {  # d14, d18, d21, d24
    1: (1.0, 4.889, 41.525, 14.8),
    2: (36.754, 5.81, 7.393, 12.258),
    3: (52.066, 2.789, 6.203, 1.156),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (0.0, 1.36200003e-06, 4.30246648e-10, -3.39244067e-14, 4.13032511e-17, 1.32820793e-19, 1.08672308e-22, -2.20434179e-25, 7.64994118e-29, 1.65535971e-32),
    13: (0.0, -6.69420557e-07, -1.11177947e-10, -2.27394283e-13, 3.4649172e-16, -3.80989001e-19, 1.85223282e-22, 1.00247579e-25, -2.25580977e-28, 1.02598042e-31),
}  # fmt: skip


def rows(d14, d18, d21, d24):
    """Surfaces 1 to 42: radius (0 is flat), thickness, index."""
    return [
        (83.6753, 2.65, 1.7725),  # 1
        (39.7706, 18.534, None),
        (200.965, 6.719, 1.53172),
        (333.8989, 11.201, None),
        (-65.0622, 2.2, 1.816),  # 5
        (-192.52, 3.019, 1.58144),
        (-120.9903, 1.15, None),
        (867.6891, 2.5, 1.62588),
        (62.7766, 14.394, 1.59522),
        (-166.9668, 10.239, None),  # 10
        (71.2997, 13.494, 1.497),
        (-126.3081, 0.3, None),
        (95.8037, 5.0, 1.64),
        (446.4611, d14, None),
        (69.058, 1.2, 2.001),  # 15
        (30.4765, 5.858, None),
        (-96.817, 1.0, 1.755),
        (41.5973, d18, None),
        (53.3289, 6.953, 1.64769),
        (-37.959, 1.0, 1.6516),  # 20
        (-188.1123, d21, None),
        (-33.4301, 1.0, 1.59522),
        (53.5105, 4.165, 1.80518),
        (-153.125, d24, None),
        (0.0, 2.105, None),  # 25
        (325.2749, 2.838, 1.804),
        (-91.0078, 0.1, None),
        (37.6232, 9.549, 1.497),
        (-30.7687, 1.201, 1.883),
        (-1079.3514, 7.036, None),  # 30
        (192.51, 4.944, 1.68853),
        (-44.6675, 0.425, None),
        (27.2974, 4.858, 1.56384),
        (57.9469, 1.0, 1.56732),
        (19.7636, 1.444, None),  # 35
        (27.1072, 8.013, 1.43875),
        (-27.1072, 1.0, 1.90366),
        (41.8199, 8.211, None),
        (122.9287, 3.041, 1.67003),
        (-89.9208, 0.0, None),  # 40
        (0.0, 2.3, 1.51633),
        (0.0, 40.029, None),  # 42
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
