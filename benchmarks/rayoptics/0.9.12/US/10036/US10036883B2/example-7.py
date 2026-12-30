"""Endoscope zoom objective, 9 elements, 1.39 to 1.79 mm, f/8 to 9.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.069  # no value depends on it

POSITIONS = {  # object distance, d5, d13
    1: (10.0, 1.074, 0.355),
    2: (2.37, 0.12, 1.309),
}


def rows(d5, d13):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.473, 1.883),  # 1
        (1.17, 0.442, 1.84666),
        (2.165, 0.49, None),
        (-2.128, 0.709, 1.84666),
        (-2.381, d5, None),  # 5
        (0.0, 0.094, None),
        (3.849, 0.709, 1.883),
        (-5.045, 0.059, None),
        (-1.485, 0.591, 1.883),
        (-1.416, 0.236, None),  # 10
        (-36.933, 0.355, 1.84666),
        (1.278, 0.675, 1.7725),
        (-4.247, d13, None),
        (-1.415, 0.473, 1.816),
        (-2.275, 0.059, None),  # 15
        (4.14, 0.709, 1.84666),
        (21.595, 0.62, None),
        (0.0, 1.182, 1.51407),
        (0.0, 0.355, 1.51),
        (0.0, 0.052, None),  # 20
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
