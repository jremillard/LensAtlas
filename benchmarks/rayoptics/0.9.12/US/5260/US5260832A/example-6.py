"""Lithography lens for 365 nm, NA 0.45, example 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 365.0  # nm
STOP = 34  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (168.112, 65.605, 1.62743),  # 1
    (887.936, 3.384, None),
    (1461.62, 13.289, 1.64868),
    (137.202, 32.228, None),
    (-467.702, 13.289, 1.58675),  # 5
    (314.339, 38.655, None),
    (564.42, 29.068, 1.6664),
    (-333.913, 0.166, None),
    (290.824, 25.751, 1.6664),
    (-1710.394, 0.166, None),  # 10
    (144.337, 26.999, 1.6664),
    (424.669, 13.289, 1.62743),
    (80.696, 25.985, None),
    (-1722.441, 13.289, 1.53577),
    (278.635, 27.968, None),  # 15
    (-202.476, 30.05, 1.53577),
    (-140.629, 0.532, None),
    (-363.277, 13.289, 1.62743),
    (218.903, 29.504, None),
    (-83.243, 13.289, 1.6664),  # 20
    (283.775, 54.746, 1.53577),
    (-148.014, 0.238, None),
    (-1124.876, 22.658, 1.53577),
    (-318.918, 0.166, None),
    (-1458.495, 24.222, 1.53577),  # 25
    (-330.471, 0.166, None),
    (755.829, 36.611, 1.62743),
    (-278.914, 0.166, None),
    (255.07, 29.666, 1.62743),
    (5559.544, 0.252, None),  # 30
    (142.643, 73.127, 1.53577),
    (-338.766, 13.289, 1.63609),
    (83.174, 19.323, None),
    (-230.675, 13.289, 1.63609),
    (165.095, 6.212, None),  # 35
    (966.343, 46.467, 1.66645),
    (-306.352, 0.166, None),
    (153.907, 90.916, 1.62743),
    (384.718, 0.166, None),
    (95.792, 26.859, 1.53577),  # 40
    (0.0, 0.166, None),
    (98.954, 51.658, 1.61935),
    (926.333, 3.877, None),
    (-272.35, 13.289, 1.6664),
    (0.0, 6.744849, None),  # 45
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
