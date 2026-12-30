"""Lithography lens with a concave mirror, 248 nm, NA 0.52, table 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 77.232  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (575.01, 25.0, 1.50855),  # 1
    (-493.082, 212.823, None),
    (171.143, 46.0, 1.50855),
    (-386.583, 2.289, None),
    (-961.355, 16.0, 1.50855),  # 5
    (154.896, 59.176, None),
    (-124.348, 14.5, 1.50855),
    (-319.079, 72.017, None),
    (743.787, 43.0, 1.50855),
    (-191.051, 22.341, None),  # 10
    (-155.712, 16.0, 1.50855),
    (-238.213, 2.0, None),
    (0.0, 154.0, 1.50855),
    (0.0, 12.0, None),
    (-315.267, -12.0, "mirror"),  # 15
    (0.0, -77.0, 1.50855),
    (0.0, 77.0, "mirror"),
    (0.0, 7.527, None),
    (-213.024, 7.8, 1.50855),
    (-293.203, 0.5, None),  # 20
    (117.503, 11.1, 1.50855),
    (1129.495, 0.848, None),
    (76.71, 23.272, 1.50855),
    (56.455, 3.958, None),
    (79.103, 9.745, 1.50855),  # 25
    (-3233.755, 5.0, None),  # 26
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
