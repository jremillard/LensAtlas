"""Lithography lens with a concave mirror, 193 nm, NA 0.6, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.4  # nm
STOP = 23
EPD = 1.0  # no value depends on it
DISTANCE = 94.539  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (5313.04, 42.33, 1.56019),  # 1
    (-329.118, 23.191, None),
    (-454.958, 18.864, 1.50138),
    (272.492, 31.123, None),
    (338.834, 31.042, 1.56019),  # 5
    (-344.186, 0.5, None),
    (229.022, 45.0, 1.56019),
    (184.586, 2.298, None),
    (208.542, 45.0, 1.56019),
    (173.2582, 56.174, None),  # 10
    (-4435.97, 42.86, 1.56019),
    (-244.757, 0.5, None),
    (-288.84, 45.0, 1.50138),
    (233.444, 5.342, None),
    (433.0, 29.121, 1.56019),  # 15
    (268.594, 10.042, None),
    (0.0, 170.0, 1.56019),
    (0.0, 10.0, None),
    (-623.184, -10.0, "mirror"),
    (0.0, -85.0, 1.56019),  # 20
    (0.0, 85.0, "mirror"),
    (0.0, 20.0, None),
    (0.0, 22.917, None),
    (-246.212, 19.407, 1.56019),
    (1018.29, 0.657, None),  # 25
    (1228.97, 32.523, 1.50138),
    (-190.064, 0.5, None),
    (-191.929, 15.0, 1.56019),
    (424.92, 1.933, None),
    (503.632, 37.933, 1.50138),  # 30
    (-260.38, 0.5, None),
    (441.375, 32.753, 1.50138),
    (-563.177, 0.5, None),
    (378.243, 23.321, 1.50138),
    (-13558.17, 0.5, None),  # 35
    (152.386, 44.866, 1.50138),
    (3098.0, 0.5, None),
    (2231.92, 15.006, 1.56019),
    (296.582, 0.533, None),
    (123.151, 38.469, 1.50138),  # 40
    (7856.19, 0.815, None),
    (7240.66, 15.0, 1.56019),
    (74.423, 7.394, None),
    (103.429, 35.012, 1.50138),
    (292.945, 1.711, None),  # 45
    (192.719, 34.643, 1.56019),
    (1452.82, 15.0, None),  # 47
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
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
