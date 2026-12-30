"""Lithography lens with a mirror, 193 nm, NA 0.7, table 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.3  # nm
STOP = 50
EPD = 1.0  # no value depends on it
DISTANCE = 40.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (441.354, 20.0, 1.560289),  # 1
    (-3082.575, 486.58, None),
    (379.755, 40.0, 1.501455),
    (-503.571, 10.819, None),
    (-538.291, 15.0, 1.560289),  # 5
    (-11216.0, 23.0, None),
    (-289.982, 15.0, 1.560289),
    (1481.373, 35.434, None),
    (-212.61, 15.0, 1.560289),
    (-422.622, 10.747, None),  # 10
    (-281.484, -10.747, "mirror"),
    (-422.622, -15.0, 1.560289),
    (-212.61, -35.434, None),
    (1481.373, -15.0, 1.560289),
    (-289.982, -23.0, None),  # 15
    (-11216.0, -15.0, 1.560289),
    (-538.291, -10.819, None),
    (-503.571, -40.0, 1.501455),
    (379.755, -391.58, None),
    (0.0, 95.0, "mirror"),  # 20
    (304.777, 35.0, 1.560289),
    (-414.139, 36.096, None),
    (-217.633, 15.0, 1.560289),
    (291.419, 15.871, None),
    (372.431, 48.0, 1.560289),  # 25
    (-351.209, 1.0, None),
    (478.05, 34.0, 1.560289),
    (-840.313, 52.353, None),
    (336.231, 20.0, 1.560289),
    (175.364, 55.562, None),  # 30
    (-230.487, 17.0, 1.560289),
    (-430.797, 1.0, None),
    (648.294, 40.0, 1.560289),
    (-404.757, 99.81, None),
    (527.066, 30.0, 1.560289),  # 35
    (-13296.0, 1.0, None),
    (288.592, 22.0, 1.560289),
    (167.355, 54.577, None),
    (-201.179, 20.0, 1.560289),
    (-801.011, 103.872, None),  # 40
    (-585.801, 36.0, 1.560289),
    (-252.132, 1.0, None),
    (457.102, 17.0, 1.560289),
    (260.61, 9.58, None),
    (343.579, 43.0, 1.560289),  # 45
    (-739.447, 1.0, None),
    (226.319, 18.5, 1.560289),
    (173.228, 16.103, None),
    (272.22, 34.0, 1.560289),
    (-7972.902, 1.0, None),  # 50
    (165.067, 34.0, 1.560289),
    (374.04, 12.889, None),
    (2219.918, 22.0, 1.501455),
    (-490.695, 0.1, None),
    (-715.705, 12.0, 1.560289),  # 55
    (134.285, 0.1, None),
    (123.907, 36.879, 1.560289),
    (111.965, 9.498, None),
    (147.332, 35.0, 1.501455),
    (-967.651, 0.1, None),  # 60
    (115.241, 69.555, 1.560289),
    (921.256, 0.1, None),
    (294.383, 28.447, 1.560289),
    (-500.0, 15.0, None),  # 64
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
