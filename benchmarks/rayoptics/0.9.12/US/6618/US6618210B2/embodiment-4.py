"""Zoom lens, 8 elements, 4.39 to 13.28 mm, f/2.7 to 3.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # object distance, d6, d15, d17
    1: (1e10, 17.04112, 3.66129, 1.5),
    2: (1e10, 7.81817, 2.98472, 6.20412),
    3: (1e10, 2.08524, 3.33348, 14.7594),
    4: (100.0, 17.04112, 3.36262, 1.79867),
    5: (100.0, 7.81817, 2.40452, 6.78432),
    6: (100.0, 2.08524, 1.5, 16.59288),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -0.00094576, 2.89e-05, -3.617e-06),
    14: (0.0, -0.00085497, 6.5751e-06, -1.9103e-06),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (21.888, 2.0, 1.80518),  # 1
        (-232.1113, 0.1, None),
        (66.0797, 1.0, 1.72916),
        (3.896, 2.9328, None),
        (102.4655, 1.5, 1.6935),  # 5
        (101.179, d6, None),
        (0.0, 1.0, None),
        (10.5283, 2.0, 1.58913),
        (-21.7004, 0.1, None),
        (6.4212, 2.563, 1.58913),  # 10
        (9.0162, 1.4081, None),
        (-21.3483, 1.0, 1.80518),
        (8.9634, 0.6094, None),
        (22.471, 1.6, 1.8061),
        (-55.2464, d15, None),  # 15
        (13.0983, 2.0, 1.48749),
        (-21.7808, d17, None),
        (0.0, 1.9, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),  # 20
        (0.0, 1.15, None),  # 21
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_6"] = focus(lens)
print(json.dumps(out))
