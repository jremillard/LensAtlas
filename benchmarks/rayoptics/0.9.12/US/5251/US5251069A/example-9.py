"""Zoom lens, 12 elements, 8 to 48 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 15
EPD = 0.4  # no value depends on it

POSITIONS = {  # d5, d11, d13, d23
    1: (1.0, 29.08, 1.0, 4.047449),
    2: (18.15, 2.42, 10.51, 4.048367),
    3: (28.09, 1.99, 1.0, 4.046287),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (-1.1902, -0.00034344375, -2.1543063e-05, 8.7141406e-08, -4.7653125e-08),
    23: (2.0351, -0.00039248625, 1.6765094e-05, -3.6826641e-06, 4.7951758e-08),
}  # fmt: skip


def rows(d5, d11, d13, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (76.224, 1.0, 1.80518),  # 1
        (36.696, 7.0, 1.62041),
        (-824.046, 0.1, None),
        (29.356, 4.7, 1.6583),
        (63.288, d5, None),  # 5
        (62.941, 1.0, 1.7725),
        (8.965, 4.06, None),
        (-37.332, 1.0, 1.7725),
        (26.689, 0.0, None),
        (16.973, 2.8, 1.80518),  # 10
        (4316.651, d11, None),
        (-15.738, 2.0, 1.80518),
        (-21.661, d13, None),
        (23.378, 3.0, 1.804),
        (-36.426, 9.59, None),  # 15
        (-9.856, 1.0, 1.80518),
        (63.901, 0.0, None),
        (39.059, 3.0, 1.7725),
        (-18.435, 0.92, None),
        (17.066, 3.0, 1.6968),  # 20
        (-876.505, 10.7, None),
        (10.515, 2.0, 1.49176),
        (14.299, d23, None),  # 23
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
