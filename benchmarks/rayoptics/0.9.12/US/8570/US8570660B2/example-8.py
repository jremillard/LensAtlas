"""Zoom lens, 23 elements, 8.2 to 164 mm, f/1.8 to 2.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 0.41  # no value depends on it

POSITIONS = {  # d11, d20, d23
    1: (0.66, 55.23, 4.4),
    2: (36.64, 13.88, 9.77),
    3: (53.04, 5.98, 1.28),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    12: (7.5886, -4.50041e-07, 7.05382e-06, 1.66019e-08, -1.80303e-08, -8.87373e-10, 7.49637e-11, 1.9934e-11, -8.01854e-13, -1.17115e-13, 5.80206e-15),
}  # fmt: skip


def rows(d11, d20, d23):
    """Surfaces 1 to 44: radius (0 is flat), thickness, index."""
    return [
        (-246.922, 1.8, 1.7495),  # 1
        (232.273, 6.64, None),
        (465.881, 1.8, 1.80518),
        (122.384, 13.88, 1.603),
        (-157.716, 7.49, None),  # 5
        (121.536, 7.47, 1.497),
        (4916.806, 0.15, None),
        (105.098, 6.38, 1.603),
        (482.6, 0.15, None),
        (69.519, 5.86, 1.72916),  # 10
        (158.452, d11, None),
        (228.519, 0.7, 1.883),
        (16.094, 5.93, None),
        (-123.222, 6.59, 1.80518),
        (-15.129, 0.7, 1.755),  # 15
        (30.692, 0.68, None),
        (23.413, 5.61, 1.60342),
        (-39.635, 0.88, None),
        (-24.853, 0.7, 1.83481),
        (-134.691, d20, None),  # 20
        (-28.312, 0.7, 1.7432),
        (46.74, 2.8, 1.84666),
        (-2634.956, d23, None),
        (0.0, 1.3, None),
        (360.024, 4.38, 1.65844),  # 25
        (-34.891, 0.15, None),
        (93.089, 2.2, 1.51633),
        (-3728.151, 0.15, None),
        (89.504, 6.0, 1.51633),
        (-32.08, 1.8, 1.834),  # 30
        (-210.91, 35.2, None),
        (50.755, 5.88, 1.51633),
        (-53.48, 1.67, None),
        (-77.656, 1.8, 1.83481),
        (28.9, 6.25, 1.51742),  # 35
        (-88.443, 4.17, None),
        (86.742, 6.93, 1.48749),
        (-30.504, 1.8, 1.834),
        (-143.178, 0.18, None),
        (52.448, 4.9, 1.51823),  # 40
        (-70.716, 4.5, None),
        (0.0, 30.0, 1.60342),
        (0.0, 16.2, 1.51633),
        (0.0, 7.5, None),  # 44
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
