"""Zoom lens, 9 elements, 102.43 to 193 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d6, d9, d15
    1: (7.055, 40.819, 4.362, 105.250279),
    2: (27.377, 20.497, 24.684, 105.160979),
    3: (41.972, 5.902, 39.279, 105.030741),
}


def rows(d3, d6, d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (113.804, 8.12, 1.6935),  # 1
        (-112.521, 2.54, 1.6727),
        (424.128, d3, None),
        (-87.131, 2.01, 1.72),
        (29.983, 5.73, 1.7847),  # 5
        (99.986, d6, None),
        (64.722, 1.46, 1.72151),
        (34.909, 9.0, 1.51112),
        (-74.582, d9, None),
        (68.175, 4.22, 1.72916),  # 10
        (-179.302, 7.03, None),
        (-44.073, 1.74, 1.57309),
        (65.55, 5.98, None),
        (-38.983, 4.94, 1.6935),
        (-29.562, d15, None),  # 15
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
