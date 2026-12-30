"""Zoom lens, 16 elements, 36 to 195 mm, f/4.1 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d20, d29
    1: (1.0, 38.844, 17.5, 51.8929),
    2: (23.399, 16.991, 3.5, 71.89434),
    3: (30.691, 1.5, 1.0, 89.89904),
}


def rows(d7, d15, d20, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (144.735, 2.0, 1.80518),  # 1
        (55.241, 6.0, 1.65844),
        (147.186, 0.1, None),
        (88.687, 4.0, 1.6968),
        (227.434, 0.1, None),  # 5
        (55.486, 5.6, 1.6968),
        (248.359, d7, None),
        (74.396, 1.2, 1.7545),
        (18.273, 7.0, None),
        (-255.545, 0.8, 1.62135),  # 10
        (54.582, 0.15, None),
        (25.925, 3.391, 1.80518),
        (105.604, 3.2, None),
        (-38.771, 0.8, 1.6968),
        (131.42, d15, None),  # 15
        (398.065, 3.0, 1.5168),
        (-46.966, 0.15, None),
        (47.832, 4.0, 1.53241),
        (-66.685, 1.2, 1.80518),
        (607.888, d20, None),  # 20
        (27.21, 4.0, 1.58144),
        (124.473, 5.0, None),
        (-268.353, 3.2, 1.80741),
        (28.891, 3.0, None),
        (-121.206, 3.0, 1.54072),  # 25
        (-41.107, 0.2, None),
        (57.651, 1.2, 1.78831),
        (38.827, 4.8, 1.54072),
        (-130.084, d29, None),  # 29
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
