"""Zoom lens, 27 elements, 10 to 441.1 mm, f/1.8 to 3.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 30
EPD = 0.5  # no value depends on it

POSITIONS = {  # d12, d19, d29, d50
    1: (2.37, 176.2, 3.3, 8.302653),
    2: (44.37, 129.14, 8.36, 8.30006),
    3: (92.37, 67.02, 22.48, 8.305509),
    4: (115.87, 19.71, 46.29, 8.313876),
    5: (121.38, 0.14, 60.36, 8.296157),
}


def rows(d12, d19, d29, d50):
    """Surfaces 1 to 50: radius (0 is flat), thickness, index."""
    return [
        (262.527, 5.5, 1.83932),  # 1
        (148.6, 0.2, None),
        (146.72, 19.47, 1.43496),
        (1711.919, 11.35, None),
        (446.535, 12.04, 1.43496),  # 5
        (-528.168, 0.07, None),
        (-522.929, 5.0, 1.77621),
        (-7601.809, 0.3, None),
        (189.702, 18.57, 1.43496),
        (-890.21, 0.3, None),  # 10
        (150.001, 11.18, 1.49845),
        (393.239, d12, None),
        (521.146, 2.0, 1.77621),
        (53.105, 4.73, None),
        (-148.563, 1.8, 1.77621),  # 15
        (51.373, 6.72, None),
        (-66.261, 1.8, 1.79025),
        (47.388, 7.8, 1.93306),
        (-366.607, d19, None),
        (633.05, 6.36, 1.43985),  # 20
        (-113.045, 0.3, None),
        (201.15, 2.5, 1.65223),
        (53.11, 13.6, 1.59143),
        (-155.23, 0.2, None),
        (131.701, 13.0, 1.62032),  # 25
        (-75.433, 2.5, 1.85501),
        (-155.034, 0.2, None),
        (95.626, 4.25, 1.48915),
        (293.766, d29, None),
        (0.0, 3.29, None),  # 30
        (-98.009, 1.8, 1.88814),
        (42.998, 0.2, None),
        (30.611, 9.58, 1.74618),
        (-32.609, 1.8, 1.88814),
        (96.858, 7.48, None),  # 35
        (-42.629, 1.6, 1.73234),
        (27.958, 15.0, 1.57047),
        (-33.727, 19.0, None),
        (-166.259, 4.99, 1.48915),
        (-28.835, 0.2, None),  # 40
        (-36.826, 2.2, 1.79013),
        (63.095, 6.18, 1.50349),
        (-47.677, 1.1, None),
        (81.999, 8.25, 1.55099),
        (-29.154, 2.2, 1.81265),  # 45
        (-92.72, 0.2, None),
        (73.62, 5.0, 1.51977),
        (-82.081, 5.0, None),
        (0.0, 50.0, 1.51825),
        (0.0, d50, None),  # 50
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
