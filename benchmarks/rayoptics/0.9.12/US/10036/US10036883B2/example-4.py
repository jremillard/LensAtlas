"""Endoscope zoom objective, 8 elements, 1.43 to 1.67 mm, f/6.1 to 6.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.071  # no value depends on it

POSITIONS = {  # object distance, d5, d11
    1: (14.0, 2.079, 0.496),
    2: (3.0, 1.362, 1.213),
}


def rows(d5, d11):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.484, 1.883),  # 1
        (2.18, 0.634, None),
        (-2.42, 0.363, 1.7725),
        (-6.561, 0.726, 1.84666),
        (-3.132, d5, None),  # 5
        (0.0, 0.097, None),
        (2.319, 0.726, 1.883),
        (7.116, 0.804, None),
        (16.804, 0.363, 1.84666),
        (1.246, 0.757, 1.7725),  # 10
        (-3.387, d11, None),
        (-1.384, 0.484, 1.816),
        (-1.964, 0.061, None),
        (2.802, 0.726, 1.84666),
        (4.195, 0.852, None),  # 15
        (0.0, 0.786, 1.51407),
        (0.0, 0.363, 1.51),
        (0.0, 0.074, None),  # 18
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
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
