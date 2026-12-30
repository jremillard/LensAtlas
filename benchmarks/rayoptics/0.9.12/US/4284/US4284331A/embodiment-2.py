"""Zoom lens, 19 elements, 8.492 to 83.377 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 0.42  # no value depends on it

POSITIONS = {  # d14, d19, d22, d35
    1: (1.8032, 52.18879, 1.77543, 57.48019),
    2: (50.9916, 3.0181, 1.7577, 57.47982),
}


def rows(d14, d19, d22, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (89.25948, 2.2, 1.6968),  # 1
        (37.73167, 18.58761, None),
        (-280.89411, 2.2, 1.64),
        (96.30269, 0.2, None),
        (62.74863, 5.42088, 1.7552),  # 5
        (114.97174, 6.93229, None),
        (-553.02689, 6.05204, 1.64),
        (-76.27086, 9.98259, None),
        (107.68714, 2.0, 1.84666),
        (46.1343, 0.29994, None),  # 10
        (47.39395, 10.69966, 1.64),
        (1428.24032, 0.2, None),
        (73.81803, 8.20348, 1.64),
        (-141.77073, d14, None),
        (162.69035, 1.2, 1.816),  # 15
        (26.88685, 4.0, None),
        (-31.0828, 1.52, 1.816),
        (23.70423, 4.0, 1.92286),
        (138.46255, d19, None),
        (-34.5928, 1.0, 1.8061),  # 20
        (29.19656, 4.02, 1.80518),
        (-402.54309, d22, None),
        (0.0, 1.93539, None),
        (-471.43668, 3.72034, 1.7552),
        (-48.24355, 0.2, None),  # 25
        (672.2354, 8.59918, 1.48749),
        (-19.86115, 1.6, 1.834),
        (-41.03616, 26.18967, None),
        (-315.04592, 6.70559, 1.60311),
        (-44.49483, 0.2, None),  # 30
        (77.8752, 2.0, 1.80518),
        (32.31798, 9.4927, 1.48749),
        (-136.69257, 0.2, None),
        (68.48806, 4.84732, 1.48749),
        (294.546, d35, None),  # 35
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
