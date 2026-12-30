"""Lithography lens with a concave mirror, 248 nm, NA 0.58, table 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 76.573  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (655.39, 25.0, 1.5085),  # 1
    (-521.224, 208.105, None),
    (169.298, 46.0, 1.5085),
    (-390.848, 4.045, None),
    (-1145.232, 16.0, 1.5085),  # 5
    (154.665, 58.096, None),
    (-121.813, 14.5, 1.5085),
    (-336.481, 71.245, None),
    (718.374, 43.0, 1.5085),
    (-174.236, 20.956, None),  # 10
    (-147.053, 16.0, 1.5085),
    (-244.332, 2.0, None),
    (0.0, 157.0, 1.5085),
    (0.0, 12.0, None),
    (-314.137, -12.0, "mirror"),  # 15
    (0.0, -78.725, 1.5085),
    (0.0, 78.725, "mirror"),
    (0.0, 5.265, None),
    (-264.219, 7.8, 1.5085),
    (-432.367, 0.5, None),  # 20
    (115.928, 11.1, 1.5085),
    (520.023, 0.5, None),
    (89.5, 9.456, 1.5085),
    (152.687, 0.788, None),
    (90.92, 13.426, 1.5085),  # 25
    (57.021, 4.05, None),
    (87.592, 9.819, 1.5085),
    (-3229.501, 5.0, None),  # 28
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
