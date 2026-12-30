"""Catadioptric lithography lens for 248 nm, 4 times smaller, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 1.0  # no value depends on it
DISTANCE = 115.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (370.2948, 30.0, 1.5085507),  # 1
    (-196.6212, 2.0, None),
    (-195.9992, 21.0, 1.5085507),
    (281.8649, 104.0, None),
    (-111.9241, 21.0, 1.5085507),  # 5
    (-100.9789, 7.5, None),
    (-97.6046, 21.0, 1.5085507),
    (-189.1799, 2.0, None),
    (-649.7924, 34.0, 1.5085507),
    (-159.9606, 104.0, None),  # 10
    (3078.1555, 28.0, 1.5085507),
    (-455.0276, 12.0, None),
    (-238.3554, 19.0, 1.5085507),
    (-407.0824, 2.0, None),
    (204.3396, 18.0, 1.5085507),  # 15
    (170.3065, 53.0, None),
    (0.0, 85.0, 1.5085507),
    (0.0, 85.0, 1.5085507),
    (0.0, 0.0, None),
    (0.0, 20.0, 1.5085507),  # 20
    (-825.0556, 7.5, None),
    (-383.2405, -7.5, "mirror"),
    (-825.0556, -20.0, 1.5085507),
    (0.0, 0.0, None),
    (0.0, -85.0, 1.5085507),  # 25
    (0.0, -85.0, 1.5085507),
    (0.0, -1.0, None),
    (-56.5102, -12.0, 1.5085507),
    (-387.1705, -0.25, None),
    (-229.1068, -5.0, 1.5085507),  # 30
    (-44.8281, -6.2, None),
    (-46.1373, -7.5, 1.5085507),
    (-52.1721, -2.0, None),
    (-64.1946, -19.6, 1.5085507),
    (-526.9378, -0.5991, None),  # 35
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
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
