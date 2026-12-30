"""Catadioptric lithography lens, 4 times smaller, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 112.472  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (977.575, 30.0, 1.5),  # 1
    (-1030.934, 15.0, None),
    (-1446.147, 20.0, 1.5),
    (-1878.184, 0.5, None),
    (316.624, 30.0, 1.5),  # 5
    (289.149, 613.035, None),
    (-407.188, 20.0, 1.5),
    (-469.137, 226.192, None),
    (-692.557, -226.192, "mirror"),
    (-469.137, -20.0, 1.5),  # 10
    (-407.188, -182.064, None),
    (-6117.578, -20.0, 1.5),
    (3775.716, -0.5, None),
    (-136.376, -71.12, 1.5),
    (881.988, -212.075, None),  # 15
    (2473.277, -20.0, 1.5),
    (-44915.848, -371.392, None),
    (608.0, 371.392, "mirror"),
    (-44915.848, 20.0, 1.5),
    (2473.277, 125.565, None),  # 20
    (254.431, 17.0, 1.5),
    (452.4, 0.01, None),
    (94.027, 46.97, 1.5),
    (69.588, 5.0, None),
    (76.436, 51.6, 1.5),  # 25
    (458.225, 11.117, None),  # 26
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
