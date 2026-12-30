"""Lithography lens with a concave mirror, 193 nm, NA 0.65, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.3  # nm
STOP = 35
EPD = 1.0  # no value depends on it
DISTANCE = 50.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-188.0568, 20.0, 1.56033),  # 1
    (-281.5034, 0.5, None),
    (431.1247, 21.392, 1.56033),
    (-288.5924, 6.668, None),
    (236.2574, 20.0, 1.56033),  # 5
    (1882.3987, 36.559, None),
    (-357.7902, 20.0, 1.56033),
    (167.6051, 23.376, None),
    (-175.6436, 20.0, 1.50146),
    (-1470.567, 12.623, None),  # 10
    (-186.9077, 20.0, 1.56033),
    (-1274.9545, 23.974, None),
    (-286.1706, 20.0, 1.56033),
    (-211.37, 0.5, None),
    (701.0264, 38.078, 1.56033),  # 15
    (-261.5668, 0.5, None),
    (-598.9669, 20.647, 1.56033),
    (-271.9048, 5.943, None),
    (-230.3536, 20.0, 1.56033),
    (-404.2724, 0.5, None),  # 20
    (-893.498, 20.0, 1.56033),
    (-524.1623, 100.0, None),
    (0.0, -220.0, "mirror"),
    (0.0, -115.0, 1.56033),
    (0.0, 115.0, "mirror"),  # 25
    (0.0, 42.59, None),
    (-205.0171, 20.0, 1.56033),
    (-362.2973, 0.5, None),
    (-584.5154, -0.5, "mirror"),
    (-362.2973, -20.0, 1.56033),  # 30
    (-205.0171, -42.59, None),
    (0.0, -115.0, 1.56033),
    (0.0, -115.0, 1.56033),
    (0.0, -10.0, None),
    (0.0, -5.0, None),  # 35
    (-214.1175, -45.0, 1.56033),
    (-1561.001, -14.542, None),
    (707.0832, -35.0, 1.56033),
    (-243.0109, -7.154, None),
    (-344.7902, -35.0, 1.50146),  # 40
    (472.9348, -0.5, None),
    (-246.5665, -35.0, 1.50146),
    (16237.247, -21.872, None),
    (-115.5125, -29.384, 1.50146),
    (-1618.628, -5.704, None),  # 45
    (703.4519, -20.0, 1.56033),
    (-672.906, -0.5, None),
    (-368.2245, -40.35, 1.56033),
    (1073.8114, -0.5, None),
    (-572.4918, -20.0, 1.56033),  # 50
    (-3000.0, -17.0, None),  # 51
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
