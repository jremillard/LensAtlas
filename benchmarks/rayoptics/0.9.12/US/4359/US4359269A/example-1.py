"""Zoom copying lens, F/5.7, 245.3 to 256 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d14, d18
    1: (450.024, 3.0, 3.0, 449.973),
    2: (535.263, 17.997, 17.997, 334.741),
    3: (350.71, 14.174, 14.174, 526.94),
}


def rows(d4, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (107.969, 4.0, 1.51633),  # 1
        (54.495, 7.07, None),
        (54.739, 8.0, 1.51823),
        (80.535, d4, None),
        (51.496, 9.1, 1.6968),  # 5
        (114.028, 9.36, 1.60342),
        (40.394, 5.0, None),
        (65.366, 4.5, 1.6516),
        (121.506, 30.1, None),
        (-149.35, 4.5, 1.6516),  # 10
        (-74.67, 5.0, None),
        (-42.391, 11.05, 1.57501),
        (-136.193, 9.1, 1.67),
        (-56.934, d14, None),
        (-97.001, 8.0, 1.51823),  # 15
        (-54.974, 3.1, None),
        (-54.65, 4.0, 1.55963),
        (-114.084, d18, None),  # 18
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
out["m_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
print(json.dumps(out))
