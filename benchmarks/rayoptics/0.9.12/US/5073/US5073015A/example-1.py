"""Zoom projection lens, 7 elements, 23.3 to 44.6 mm, f/6.5 to 4.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15, d17
    1: (2.1, 22.8, -0.186236),
    2: (8.5, 15.2, -0.08716421),
    3: (18.9, 9.1, -0.06604081),
}


def rows(d4, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-178.16, 1.0, 1.7883),  # 1
        (15.0, 1.6, None),
        (16.24, 2.7, 1.683),
        (50.96, d4, None),
        (18.26, 2.2, 1.67),  # 5
        (288.26, 0.4, None),
        (10.96, 2.5, 1.72),
        (23.75, 0.6, None),
        (701.39, 2.2, 1.8052),
        (9.24, 2.5, None),  # 10
        (18.96, 2.8, 1.5657),
        (-23.96, 0.0, None),
        (0.0, 13.5, None),
        (-13.37, 1.7, 1.4931),
        (-24.2, d15, None),  # 15
        (0.0, 3.0, 1.5168),
        (0.0, d17, None),  # 17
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
