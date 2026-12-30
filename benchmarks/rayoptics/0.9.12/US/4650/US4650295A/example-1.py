"""Zoom lens, 12 elements, 301.07 to 224.609 mm, f/16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d16, d22
    1: (565.788, 1.484, 1.484, 565.787042),
    2: (762.962, 5.184, 5.184, 362.064926),
    3: (856.666, 11.184, 11.184, 256.894307),
}


def rows(d6, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (70.375, 2.5, 1.49782),  # 1
        (35.95, 7.0, None),
        (565.724, 3.0, 1.6228),
        (121.289, 0.1, None),
        (48.665, 3.8, 1.64831),  # 5
        (72.048, d6, None),
        (65.77, 5.0, 1.62041),
        (0.0, 0.1, None),
        (41.913, 5.0, 1.53996),
        (2425.39, 3.0, 1.67163),  # 10
        (41.871, 25.66, None),
        (-41.871, 3.0, 1.67163),
        (-2425.39, 5.0, 1.53996),
        (-41.913, 0.1, None),
        (0.0, 5.0, 1.62041),  # 15
        (-65.77, d16, None),
        (-72.048, 3.8, 1.64831),
        (-48.665, 0.1, None),
        (-121.289, 3.0, 1.6228),
        (-565.724, 7.0, None),  # 20
        (-35.95, 2.5, 1.49782),
        (-70.375, d22, None),  # 22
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
out["m_1"] = abs(magnification(lens))
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = abs(magnification(lens))
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = abs(magnification(lens))
print(json.dumps(out))
