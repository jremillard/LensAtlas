"""Zoom lens, 14 elements, 100 to 300 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d23
    1: (5.4411, 38.7685, 27.2117, 72.207597),
    2: (47.4411, 19.7209, 4.2593, 72.207627),
    3: (61.4411, 0.6732, 9.3069, 72.207937),
}


def rows(d5, d10, d13, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (142.15007, 3.0, 1.80518),  # 1
        (79.71789, 7.0, 1.58913),
        (2606.38884, 0.2, None),
        (112.27154, 5.0, 1.51633),
        (97257.98252, d5, None),  # 5
        (-380.82601, 1.5, 1.6968),
        (53.09704, 3.25966, None),
        (-62.61641, 1.5, 1.6968),
        (44.13338, 3.59112, 1.80518),
        (927.22035, d10, None),  # 10
        (122.46558, 5.46909, 1.53172),
        (-34.69593, 2.4, 1.80518),
        (-62.17982, d13, None),
        (37.00682, 4.0, 1.50137),
        (82.21954, 1.0, None),  # 15
        (53.52816, 2.5, 1.80518),
        (25.97685, 3.95989, 1.5927),
        (91.48706, 40.55555, None),
        (224.54666, 3.5, 1.64),
        (-127.46254, 4.91412, None),  # 20
        (-31.80175, 1.5, 1.7725),
        (280.30976, 3.85319, 1.64796),
        (-64.12158, d23, None),  # 23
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
