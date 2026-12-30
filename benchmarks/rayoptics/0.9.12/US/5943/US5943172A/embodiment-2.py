"""Lithography lens for 248 nm, NA 0.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 30  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 104.463  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-1005.7303, 27.057, 1.5084),  # 1
    (-242.3713, 0.902, None),
    (198.7984, 36.076, 1.5084),
    (-410.6835, 0.902, None),
    (410.6569, 20.743, 1.5084),  # 5
    (164.0982, 16.968, None),
    (-577.3546, 7.103, 1.5084),
    (220.5003, 21.722, None),
    (-2299.6759, 11.791, 1.5084),
    (239.8323, 56.834, None),  # 10
    (-83.866, 11.774, 1.5084),
    (569.383, 9.926, None),
    (4369.6878, 36.076, 1.5084),
    (-161.8797, 0.908, None),
    (618.2334, 46.898, 1.5084),  # 15
    (-226.6034, 0.902, None),
    (517.8291, 28.86, 1.5084),
    (-596.5503, 0.902, None),
    (420.173, 22.547, 1.5084),
    (-1486.4541, 0.902, None),  # 20
    (207.6906, 33.123, 1.5084),
    (763.7778, 58.329, None),
    (-749.2745, 4.711, 1.5084),
    (105.2462, 25.616, None),
    (-192.2109, 8.636, 1.5084),  # 25
    (289.9961, 61.304, None),
    (-76.3017, 11.413, 1.5084),
    (2375.1095, 11.543, None),
    (-293.8675, 23.754, 1.5084),
    (-146.9279, 1.351, None),  # 30
    (-5982.1919, 38.778, 1.5084),
    (-150.0799, 0.902, None),
    (668.2708, 32.468, 1.5084),
    (-358.0266, 0.902, None),
    (260.1426, 32.303, 1.5084),  # 35
    (2254.1516, 0.902, None),
    (168.415, 28.563, 1.5084),
    (356.6433, 0.904, None),
    (111.6498, 74.854, 1.5084),
    (76.7274, 53.929, None),  # 40
    (48.9164, 18.814, 1.5084),
    (110.4062, 12.6462, None),  # 42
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
out["magnification"] = abs(magnification(lens))
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
