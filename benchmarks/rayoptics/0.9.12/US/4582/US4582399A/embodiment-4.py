"""Zoom lens, 12 elements, 76 to 146 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d10, d13, d22
    1: (1e10, 2.217, 22.285, 8.172, 53.32772),
    2: (3754.4, 5.12, 22.285, 8.172, 53.32774),
    3: (1e10, 27.662, 0.601, 4.412, 53.32704),
    4: (7508.2, 29.094, 0.601, 4.412, 53.32706),
}


def rows(d5, d10, d13, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (110.8822, 6.5, 1.617),  # 1
        (-112.4859, 2.5, 1.80518),
        (-519.9799, 0.2, None),
        (119.6558, 4.0, 1.48749),
        (-1448.6721, d5, None),  # 5
        (-143.9423, 4.0, 1.80518),
        (-41.9617, 1.7, 1.48749),
        (52.6514, 4.4, None),
        (-40.4673, 1.4, 1.617),
        (134.6846, d10, None),  # 10
        (123.8962, 6.5, 1.50378),
        (-25.5701, 2.0, 1.69895),
        (-51.8687, d13, None),
        (0.0, 1.5, None),
        (23.9862, 6.7, 1.48749),  # 15
        (2509.3471, 0.7, None),
        (475.6668, 2.1369, 1.834),
        (84.9005, 20.1619, None),
        (73.949, 3.2, 1.8044),
        (-502.5539, 3.7, None),  # 20
        (-20.0936, 2.0, 1.7725),
        (-37.3404, d22, None),  # 22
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
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_4"] = magnification(lens)
print(json.dumps(out))
