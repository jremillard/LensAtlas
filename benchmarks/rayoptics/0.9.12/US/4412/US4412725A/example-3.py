"""Zoom lens, 8 elements, 20.5 to 39 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (38.41, 23.488052),
    2: (17.29, 27.507802),
    3: (1.0, 33.40577),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (211.464, 5.25, 1.741),  # 1
        (28.909, 7.78, None),
        (203.911, 1.28, 1.6968),
        (112.942, 0.72, None),
        (38.33, 3.27, 1.80518),  # 5
        (53.0, d6, None),
        (34.28, 5.02, 1.755),
        (-103.398, 0.1, None),
        (19.175, 3.28, 1.72916),
        (47.4, 2.38, None),  # 10
        (-73.4, 5.78, 1.80518),
        (15.658, 2.05, None),
        (224.007, 2.19, 1.883),
        (-24.846, 1.85, None),
        (-10.968, 1.78, 1.883),  # 15
        (-11.533, d16, None),  # 16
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
