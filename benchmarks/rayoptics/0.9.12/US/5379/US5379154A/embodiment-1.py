"""Zoom lens, 12 elements, 39 to 102 mm, f/4.08 to 8.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17, d23
    1: (3.2347, 15.0298, 8.973618),
    2: (10.3035, 7.2691, 31.087808),
    3: (17.0677, 3.1954, 48.896995),
}


def rows(d6, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (-114.155, 1.5, 1.80384),  # 1
        (34.074, 1.0, None),
        (34.383, 5.3, 1.6172),
        (-45.27, 0.1, None),
        (30.065, 2.6, 1.62041),  # 5
        (73.586, d6, None),
        (-22.875, 1.1, 1.80411),
        (13.576, 3.1, 1.74),
        (-88.72, 0.8, None),
        (-491.918, 2.0, 1.5168),  # 10
        (-19.079, 2.0, None),
        (0.0, 2.0, None),
        (-14.37, 5.7, 1.5186),
        (-9.069, 1.4, 1.86074),
        (-13.774, 0.1, None),  # 15
        (70.726, 2.7, 1.5186),
        (-26.349, d17, None),
        (-47.072, 3.4, 1.7552),
        (-18.922, 2.2, None),
        (-17.796, 1.3, 1.84042),  # 20
        (-124.763, 4.0, None),
        (-16.876, 1.4, 1.6968),
        (-46.779, d23, None),  # 23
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
