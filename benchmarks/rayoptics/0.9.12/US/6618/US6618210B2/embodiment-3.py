"""Zoom lens, 7 elements, 4.39 to 13.28 mm, f/2.7 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # object distance, d6, d14, d16
    1: (1e10, 17.09115, 4.72311, 1.5),
    2: (1e10, 7.30302, 3.8053, 6.53742),
    3: (1e10, 1.4, 3.35776, 15.30673),
    4: (100.0, 17.09115, 4.41989, 1.80322),
    5: (100.0, 7.30302, 3.23129, 7.11143),
    6: (100.0, 1.4, 1.5, 17.16449),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 0.00061115, 6.3032e-07, 1.3229e-06),
    14: (0.0, 0.00098979, 1.9313e-05, 4.2402e-07),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (31.2493, 1.95, 1.84666),  # 1
        (-65.0991, 0.6808, None),
        (-444.0763, 1.0, 1.7725),
        (3.9935, 3.8998, None),
        (-137.8476, 1.8521, 1.8061),  # 5
        (-51.1701, d6, None),
        (0.0, 1.0, None),
        (7.7924, 2.2, 1.58913),
        (-22.141, 0.1, None),
        (7.3555, 2.9, 1.51633),  # 10
        (-7.3364, 1.0, 1.834),
        (7.7514, 0.9, None),
        (0.0, 1.2, 1.58913),
        (-589.1299, d14, None),
        (15.6009, 2.0, 1.48749),  # 15
        (-17.1493, d16, None),
        (0.0, 1.9, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, 1.15, None),  # 20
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
