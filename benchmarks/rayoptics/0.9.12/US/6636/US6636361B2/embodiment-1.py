"""Zoom projection lens, 13 elements, 37.4 to 44.5 mm, f/2 to 2.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d18, d23, d33
    1: (10.34, 9.61, 8.78, 0.5, 1.521161),
    2: (0.96, 10.37, 9.93, 7.97, 1.514419),
}


def rows(d6, d14, d18, d23, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (124.237, 1.6, 1.528),  # 1
        (23.946, 6.2, None),
        (-112.008, 1.5, 1.487),
        (48.761, 0.2, None),
        (36.585, 4.24, 1.771),  # 5
        (373.156, d6, None),
        (78.882, 1.6, 1.805),
        (42.607, 0.15, None),
        (44.911, 3.63, 1.82),
        (-308.409, 0.15, None),  # 10
        (42.044, 4.12, 1.773),
        (-140.819, 0.14, None),
        (-131.098, 1.35, 1.847),
        (246.28, d14, None),
        (79.72, 2.65, 1.821),  # 15
        (-57.863, 0.15, None),
        (-69.638, 0.95, 1.548),
        (22.874, d18, None),
        (-16.86, 1.54, 1.728),
        (58.49, 8.52, 1.487),  # 20
        (-24.0, 0.15, None),
        (-2251.194, 5.03, 1.658),
        (-43.328, d23, None),
        (87.194, 6.02, 1.741),
        (-83.121, 10.5, None),  # 25
        (0.0, 26.0, 1.516),
        (0.0, 0.0, None),
        (0.0, 0.8, 1.76),
        (0.0, 0.0, None),
        (0.0, 0.2, 1.5),  # 30
        (0.0, 0.0, None),
        (0.0, 2.3, 1.49),
        (0.0, d33, None),  # 33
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
print(json.dumps(out))
