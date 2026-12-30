"""Zoom lens, 17 elements, 18.7 to 188 mm, f/3.55 to 6.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.93  # no value depends on it

POSITIONS = {  # d5, d13, d19, d26, d32
    1: (1.0, 23.9, 0.9, 1.8, 38.651766),
    2: (36.0, 8.3, 0.9, 1.8, 72.235794),
    3: (57.3, 1.0, 1.9, 2.3, 96.829775),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-31.2672, 7.83e-05, -5.54e-07, 3.32e-09, -1.18e-11, 1.88e-14),
    28: (-5.9613, -9.15e-05, 3.67e-07, -3.27e-09, 1.76e-11, -6.39e-14),
}  # fmt: skip


def rows(d5, d13, d19, d26, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (88.3686, 1.4, 1.834),  # 1
        (51.2341, 9.8, 1.49782),
        (588.9823, 0.12, None),
        (65.0932, 6.4, 1.49782),
        (-3559.641, d5, None),  # 5
        (37.4711, 1.2, 1.77377),
        (10.8979, 6.4, None),
        (-29.5092, 1.0, 1.883),
        (58.339, 0.15, None),
        (26.3202, 4.22, 1.84666),  # 10
        (-34.7037, 1.05, None),
        (-18.68, 1.0, 1.804),
        (-67.5427, d13, None),
        (0.0, 1.63, None),
        (23.9912, 3.18, 1.49782),  # 15
        (-62.5375, 0.12, None),
        (33.2119, 4.26, 1.49782),
        (-21.0524, 0.9, 1.80518),
        (-74.247, d19, None),
        (358.8111, 0.8, 1.741),  # 20
        (18.2134, 2.5, 1.80518),
        (45.8626, 2.0, None),
        (-50.0, 0.8, 1.72916),
        (-254.5612, 1.2, None),
        (-248.365, 1.9, 1.603),  # 25
        (-49.5474, d26, None),
        (-30.0, 4.0, 1.49697),
        (-20.4714, 0.08, None),
        (43.8397, 4.25, 1.48749),
        (-31.5343, 1.4, None),  # 30
        (-16.1983, 1.63, 1.834),
        (-30.099, d32, None),  # 32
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
