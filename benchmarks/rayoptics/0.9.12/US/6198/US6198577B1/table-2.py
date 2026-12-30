"""Lens for reading multiwell plates, telecentric on both sides, NA 0.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 25.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (762.2032, 18.00098, 1.5168),  # 1
    (-1583.1058, 315.2902, None),
    (-2239.899, 19.99996, 1.5168),
    (-469.4682, 98.4758, None),
    (736.3968, 22.9997, 1.65113),  # 5
    (-499.9228, 8.128, None),
    (176.2252, 25.00122, 1.65113),
    (673.1, 0.9906, None),
    (67.1576, 31.2293, 1.77314),
    (76.8096, 0.0, None),  # 10
    (76.8096, 8.20928, 1.84666),
    (39.7256, 39.0652, None),
    (0.0, 18.669, None),
    (-46.6344, 5.66928, 1.84666),
    (360.9848, 0.0, None),  # 15
    (360.9848, 38.28034, 1.77314),
    (-70.5104, 2.4384, None),
    (167.3606, 33.10128, 1.6968),
    (-210.4136, 3.048, None),
    (71.0692, 27.0002, 1.6968),  # 20
    (265.811, 2.0828, None),
    (131.953, 25.00122, 1.5168),
    (196.9008, 7.112, None),
    (-183.7944, 5.00126, 1.8061),
    (0.0, 12.68976, None),  # 25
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
