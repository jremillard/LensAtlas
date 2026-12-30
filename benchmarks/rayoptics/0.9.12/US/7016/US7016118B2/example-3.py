"""Zoom projection lens, 30.9 to 37.8 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d13, d15, d20
    1: (8.8, 8.37, 1.02, 7.9, 0.65),
    2: (1.16, 7.57, 4.11, 7.02, 6.88),
}


def rows(d6, d11, d13, d15, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (50.696, 1.8, 1.585),  # 1
        (20.444, 8.07, None),
        (-115.739, 1.6, 1.524),
        (41.495, 0.47, None),
        (32.645, 3.41, 1.839),  # 5
        (67.728, d6, None),
        (49.413, 4.79, 1.839),
        (-195.99, 0.15, None),
        (46.529, 6.23, 1.839),
        (-38.652, 1.5, 1.854),  # 10
        (109.615, d11, None),
        (85.494, 2.74, 1.489),
        (-110.816, d13, None),
        (50.986, 1.0, 1.518),
        (19.862, d15, None),  # 15
        (-13.668, 1.35, 1.854),
        (83.143, 8.16, 1.605),
        (-20.398, 0.15, None),
        (-2553.024, 5.69, 1.839),
        (-41.401, d20, None),  # 20
        (97.125, 6.2, 1.839),
        (-85.514, 5.0, None),
        (0.0, 30.03, 1.518),
        (0.0, 2.863972, None),  # 24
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
