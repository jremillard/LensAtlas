"""Endoscope zoom objective, 8 elements, 1.32 to 1.67 mm, f/7 to 8.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.066  # no value depends on it

POSITIONS = {  # object distance, d5, d11
    1: (13.0, 0.935, 0.381),
    2: (2.36, 0.055, 1.261),
}


def rows(d5, d11):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.44, 1.883),  # 1
        (1.766, 0.627, None),
        (-4.105, 0.44, 1.72916),
        (4.637, 0.66, 1.92286),
        (-5.327, d5, None),  # 5
        (0.0, 0.088, None),
        (1.481, 0.55, 1.883),
        (1.956, 0.275, None),
        (14.462, 0.33, 1.92286),
        (1.04, 0.66, 1.883),  # 10
        (-2.112, d11, None),
        (-1.13, 0.44, 1.883),
        (-1.923, 0.057, None),
        (2.667, 0.66, 1.84666),
        (8.298, 0.6, None),  # 15
        (0.0, 1.32, 1.51407),
        (0.0, 0.25, 1.51),
        (0.0, 0.047, None),  # 18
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
