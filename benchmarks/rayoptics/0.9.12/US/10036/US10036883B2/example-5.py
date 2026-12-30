"""Endoscope zoom objective, 8 elements, 1.06 to 1.44 mm, f/5.6 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.053  # no value depends on it

POSITIONS = {  # object distance, d5, d11
    1: (9.99, 1.778, 0.537),
    2: (1.93, 0.868, 1.447),
}


def rows(d5, d11):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.364, 1.883),  # 1
        (1.584, 0.552, None),
        (-2.222, 0.273, 1.7725),
        (10.497, 0.546, 1.84666),
        (-2.655, d5, None),  # 5
        (0.0, 0.073, None),
        (1.256, 0.546, 1.883),
        (1.344, 0.25, None),
        (2.564, 0.273, 1.92286),
        (1.036, 0.446, 1.72916),  # 10
        (-2.46, d11, None),
        (-1.018, 0.364, 1.816),
        (-1.438, 0.187, None),
        (2.319, 0.546, 1.84666),
        (4.873, 0.444, None),  # 15
        (0.0, 0.81, 1.51407),
        (0.0, 0.346, 1.51),
        (0.0, 0.065, None),  # 18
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
