"""Zoom lens, 14 elements, 100 to 300 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d23
    1: (5.4421, 37.8445, 26.7174, 80.460445),
    2: (46.6792, 19.1428, 4.182, 80.460568),
    3: (60.4249, 0.4412, 9.1379, 80.460438),
}


def rows(d5, d10, d13, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (140.16742, 2.94551, 1.80518),  # 1
        (78.67826, 6.87285, 1.58913),
        (2853.54186, 0.19637, None),
        (110.4711, 4.90918, 1.51633),
        (59522.0827, d5, None),  # 5
        (-630.23264, 1.47275, 1.6968),
        (49.94571, 3.16932, None),
        (-54.81991, 1.47275, 1.6968),
        (46.44924, 3.52589, 1.80518),
        (-2089.27067, d10, None),  # 10
        (126.42425, 5.36975, 1.53172),
        (-33.20077, 2.35641, 1.80518),
        (-59.1878, d13, None),
        (34.7053, 3.92734, 1.61375),
        (80.51276, 0.98184, None),  # 15
        (57.98799, 2.45459, 1.80518),
        (28.40067, 3.88796, 1.5927),
        (68.6181, 32.91106, None),
        (143.2858, 3.43643, 1.60311),
        (-117.87205, 3.43434, None),  # 20
        (-28.89701, 1.47275, 1.7725),
        (227.15648, 3.7832, 1.64769),
        (-59.28424, d23, None),  # 23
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
