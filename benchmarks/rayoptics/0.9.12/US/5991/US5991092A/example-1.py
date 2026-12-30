"""Zoom lens, 28 elements, 8.47 to 146.45 mm, f/1.54 to 1.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 35
EPD = 0.42  # no value depends on it

POSITIONS = {  # d16, d23, d32, d55
    1: (5.61, 174.99, 4.14, 16.48653),
    2: (120.0, 29.99, 34.75, 16.48714),
    3: (131.86, 5.14, 47.76, 16.47419),
}


def rows(d16, d23, d32, d55):
    """Surfaces 1 to 55: radius (0 is flat), thickness, index."""
    return [
        (557.674, 4.3, 1.7725),  # 1
        (112.434, 28.0, None),
        (-261.504, 3.8, 1.7725),
        (1511.372, 1.0, None),
        (220.911, 10.0, 1.84665),  # 5
        (1851.518, 3.5, None),
        (140.717, 20.0, 1.43875),
        (-533.163, 0.2, None),
        (327.636, 3.7, 1.80517),
        (123.96, 10.0, None),  # 10
        (256.585, 14.0, 1.497),
        (-390.798, 0.2, None),
        (199.332, 13.5, 1.497),
        (-1588.801, 0.2, None),
        (178.311, 10.5, 1.58913),  # 15
        (1463.638, d16, None),
        (312.156, 3.0, 1.741),
        (60.683, 9.0, None),
        (-124.275, 2.0, 1.80609),
        (87.224, 7.0, None),  # 20
        (-97.663, 2.0, 1.72916),
        (66.987, 8.3, 1.84665),
        (-198.16, d23, None),
        (380.255, 7.0, 1.497),
        (-115.029, 0.2, None),  # 25
        (521.702, 2.4, 1.84665),
        (90.397, 10.0, 1.497),
        (-174.832, 0.2, None),
        (103.262, 8.0, 1.497),
        (-183.397, 0.2, None),  # 30
        (96.388, 6.0, 1.497),
        (1604.787, d32, None),
        (-88.209, 2.0, 1.7725),
        (97.939, 5.0, None),
        (0.0, 6.5, None),  # 35
        (-326.15, 2.0, 1.7725),
        (26.576, 7.4, 1.84665),
        (-121.151, 5.3, None),
        (-31.96, 2.0, 1.804),
        (-473.687, 13.2, None),  # 40
        (-84.889, 6.5, 1.73399),
        (-37.823, 4.0, None),
        (-335.152, 5.0, 1.5168),
        (-58.32, 0.2, None),
        (47.132, 5.0, 1.51741),  # 45
        (76.556, 2.0, 1.8348),
        (34.723, 5.0, None),
        (47.849, 12.3, 1.5168),
        (-28.721, 2.0, 1.80517),
        (-384.461, 0.2, None),  # 50
        (81.724, 9.7, 1.5168),
        (-46.855, 0.0, None),
        (0.0, 33.0, 1.58267),
        (0.0, 13.2, 1.51633),
        (0.0, d55, None),  # 55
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
