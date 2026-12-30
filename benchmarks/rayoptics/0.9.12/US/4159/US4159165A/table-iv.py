"""Zoom lens, 10 elements, 24.5 to 47.5 mm, f/3.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d19
    1: (28.03, 39.04203),
    2: (0.1, 58.41758),
}


def rows(d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (138.914, 4.31, 1.723),  # 1
        (1344.1, 0.2, None),
        (81.344, 3.49, 1.743),
        (23.258, 9.96, None),
        (243.411, 2.5, 1.773),  # 5
        (24.659, 3.98, None),
        (28.163, 4.0, 1.699),
        (115.448, d8, None),
        (57.556, 5.0, 1.589),
        (-17.206, 7.8, 1.805),  # 10
        (-31.637, 1.0, None),
        (19.584, 3.5, 1.673),
        (158.949, 0.61, None),
        (-133.809, 4.57, 1.805),
        (23.426, 1.65, None),  # 15
        (57.142, 2.97, 1.805),
        (25.594, 1.67, None),
        (504.434, 3.7, 1.67),
        (-25.54, d19, None),  # 19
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
