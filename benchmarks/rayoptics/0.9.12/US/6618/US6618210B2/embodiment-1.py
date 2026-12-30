"""Zoom lens, 9 elements, 4.39 to 13.28 mm, f/2.6 to 3.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.22  # no value depends on it

POSITIONS = {  # object distance, d8, d16, d18
    1: (1e10, 14.86375, 3.86743, 1.5),
    2: (1e10, 6.83898, 4.28784, 5.77836),
    3: (1e10, 1.4, 3.41189, 14.68381),
    4: (100.0, 14.86375, 3.58234, 1.78509),
    5: (100.0, 6.83898, 3.71649, 6.3497),
    6: (100.0, 1.4, 1.5, 16.5957),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, 0.00076443, 3.152e-05, -6.3998e-07),
}  # fmt: skip


def rows(d8, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (22.3939, 1.8, 1.80518),  # 1
        (348.5738, 0.1, None),
        (15.7649, 1.0, 1.8061),
        (4.0548, 2.8, None),
        (-11.4208, 0.8, 1.58913),  # 5
        (21.0401, 0.1309, None),
        (8.5617, 1.8749, 1.80518),
        (19.837, d8, None),
        (0.0, 1.0, None),
        (9.2527, 1.9, 1.58913),  # 10
        (-20.2043, 0.1, None),
        (6.8812, 3.1, 1.51633),
        (-8.7661, 1.0, 1.801),
        (7.3857, 0.9, None),
        (132.9473, 1.6, 1.58913),  # 15
        (-62.6369, d16, None),
        (12.4195, 2.0, 1.48749),
        (-20.1996, d18, None),
        (0.0, 1.9, 1.54771),
        (0.0, 0.8, None),  # 20
        (0.0, 0.75, 1.51633),
        (0.0, 1.15, None),  # 22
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
