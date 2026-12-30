"""Lithography lens with a concave mirror, 193 nm, NA 0.6, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.4  # nm
STOP = 37
EPD = 1.0  # no value depends on it
DISTANCE = 70.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (341.2, 20.0, 1.560194),  # 1
    (-1091.965, 0.5, None),
    (265.607, 22.88, 1.560194),
    (-574.035, 1.392, None),
    (-13337.789, 20.0, 1.560194),  # 5
    (332.064, 35.916, None),
    (-275.075, 20.0, 1.560194),
    (206.41, 19.511, None),
    (-271.275, 20.0, 1.560194),
    (1139.57, 22.244, None),  # 10
    (-147.673, 23.783, 1.560194),
    (-821.846, 18.163, None),
    (-280.185, 24.133, 1.560194),
    (-202.276, 0.5, None),
    (69284.072, 41.298, 1.501375),  # 15
    (-230.221, 0.5, None),
    (2305.962, 34.012, 1.560194),
    (-377.993, 120.0, None),
    (0.0, -120.0, "mirror"),
    (14475.428, -25.0, 1.560194),  # 20
    (1059.011, -70.0, None),
    (0.0, -100.0, 1.560194),
    (0.0, 100.0, "mirror"),
    (0.0, 2.0, None),
    (0.0, 12.0, 1.560194),  # 25
    (0.0, 25.28, None),
    (-247.692, 20.0, 1.560194),
    (-759.263, 4.155, None),
    (-587.489, -4.155, "mirror"),
    (-759.263, -20.0, 1.560194),  # 30
    (-247.692, -25.28, None),
    (0.0, -12.0, 1.560194),
    (0.0, -2.0, None),
    (0.0, -100.0, 1.560194),
    (0.0, -100.0, 1.560194),  # 35
    (0.0, -10.0, None),
    (0.0, -17.527, None),
    (-195.435, -36.117, 1.501375),
    (988.951, -6.087, None),
    (479.971, -21.208, 1.560194),  # 40
    (-795.27, -0.5, None),
    (-547.87, -31.004, 1.501375),
    (629.85, -0.5, None),
    (-192.633, -25.0, 1.501375),
    (-649.405, -0.5, None),  # 45
    (-129.125, -22.497, 1.501375),
    (-316.689, -11.395, None),
    (910.042, -24.583, 1.560194),
    (-85.152, -1.877, None),
    (-86.103, -31.27, 1.501375),  # 50
    (-1752.508, -0.5, None),
    (-145.029, -45.0, 1.560194),
    (2827.09, -17.0, None),  # 53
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
