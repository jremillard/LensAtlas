"""Endoscope zoom objective, 9 elements, 1.12 to 1.49 mm, f/6.8 to 8.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.056  # no value depends on it

POSITIONS = {  # object distance, d5, d13
    1: (13.0, 1.278, 0.285),
    2: (2.08, 0.323, 1.24),
}


def rows(d5, d13):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.38, 1.883),  # 1
        (1.954, 0.456, None),
        (-2.088, 0.285, 1.7725),
        (-13.434, 0.57, 1.84666),
        (-2.523, d5, None),  # 5
        (0.0, 0.076, None),
        (2.348, 0.57, 1.883),
        (4.849, 0.076, None),
        (-3.303, 0.475, 1.883),
        (-1.415, 0.235, None),  # 10
        (-5.113, 0.285, 1.84666),
        (1.197, 0.539, 1.7725),
        (-3.003, d13, None),
        (-1.173, 0.38, 1.816),
        (-1.566, 0.048, None),  # 15
        (2.477, 0.57, 1.84666),
        (4.201, 0.5, None),
        (0.0, 0.84, 1.51407),
        (0.0, 0.283, 1.51),
        (0.0, 0.065, None),  # 20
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
