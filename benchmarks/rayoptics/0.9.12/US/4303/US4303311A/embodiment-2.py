"""Zoom lens, 10 elements, 52.9 to 80.1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d16, d19
    1: (36.533, 27.9013, 37.0),
    2: (22.0641, 9.3444, 70.0),
    3: (6.8608, 8.474, 86.1),
}


def rows(d8, d16, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (81.912, 10.2, 1.59507),  # 1
        (-398.128, 0.9, None),
        (231.32, 1.9, 1.6779),
        (47.0, 8.5, None),
        (-250.27, 1.9, 1.713),  # 5
        (34.11, 6.9, None),
        (41.2, 4.9, 1.56965),
        (552.564, d8, None),
        (47.04, 2.8, 1.6583),
        (-173.84, 0.1, None),  # 10
        (24.2, 3.79, 1.6968),
        (45.77, 4.89, None),
        (-146.51, 1.9, 1.80518),
        (23.2, 5.3, None),
        (141.79, 9.6, 1.62588),  # 15
        (-33.244, d16, None),
        (-70.0, 1.5, 1.62041),
        (-768.8, 3.0, 1.6223),
        (-98.862, d19, None),  # 19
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
