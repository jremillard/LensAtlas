"""Zoom lens, 11 elements, 72.45 to 193 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d19
    1: (1.539, 34.868, 41.606688),
    2: (16.77, 19.637, 55.548214),
    3: (31.307, 5.1, 70.60598),
}


def rows(d3, d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (88.884, 2.3, 1.80518),  # 1
        (46.226, 9.0, 1.62374),
        (-265.706, d3, None),
        (243.87, 5.01, 1.7552),
        (-35.216, 1.5, 1.66672),  # 5
        (52.143, 5.27, None),
        (-38.718, 1.3, 1.7725),
        (-258.801, d8, None),
        (90.813, 7.05, 1.67003),
        (-27.536, 1.5, 1.7847),  # 10
        (-117.766, 0.1, None),
        (37.888, 6.52, 1.51823),
        (-124.108, 1.56, None),
        (-150.179, 1.96, 1.7725),
        (432.63, 31.67, None),  # 15
        (77.454, 2.85, 1.71736),
        (-330.833, 6.62, None),
        (-26.59, 1.2, 1.7725),
        (-76.93, d19, None),  # 19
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
