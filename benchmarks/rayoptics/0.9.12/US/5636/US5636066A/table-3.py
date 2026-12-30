"""Lithography lens for 248 nm with two concave mirrors, 5 times smaller, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 29  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 242.8  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (692.22, 30.0, 1.508327),  # 1
    (338.85, 8.0, None),
    (348.61, 51.0, 1.508327),
    (-956.35, 1.0, None),
    (643.35, 36.0, 1.508327),  # 5
    (306.37, 13.0, None),
    (331.41, 47.0, 1.508327),
    (700.66, 597.0, None),
    (1680.47, 30.0, 1.508327),
    (487.83, 40.0, None),  # 10
    (-832.45, 60.0, 1.508327),
    (-424.04, 100.0, None),
    (4193.07, 60.0, 1.508327),
    (-1389.72, 19.0, None),
    (-697.68, 40.0, 1.508327),  # 15
    (-1813.61, 3.0, None),
    (690.96, 60.0, 1.508327),
    (2468.91, 890.2, None),
    (-828.71, 34.0, 1.508327),
    (-3464.81, 24.0, None),  # 20
    (-858.47, -24.0, "mirror"),
    (-3464.81, -34.0, 1.508327),
    (-828.71, -1296.7, None),
    (883.05, -34.0, 1.508327),
    (5743.26, -24.0, None),  # 25
    (833.2, 24.0, "mirror"),
    (5743.26, 34.0, 1.508327),
    (883.05, 860.5, None),
    (528.8, 60.0, 1.467845),
    (-447.01, 7.0, None),  # 30
    (-368.84, 20.0, 1.508327),
    (-1406.21, 1.0, None),
    (256.78, 50.0, 1.467845),
    (2448.55, 1.0, None),
    (195.15, 56.0, 1.467845),  # 35
    (738.72, 5.8, None),
    (2843.45, 20.0, 1.508327),
    (120.29, 5.0, None),
    (121.81, 60.0, 1.467845),
    (-833.9, 5.0, None),  # 40
    (-495.91, 24.0, 1.508327),
    (2014.55, 4.0, None),
    (117.12, 36.0, 1.467845),
    (-1170.37, 4.0, None),
    (-2005.41, 20.0, 1.508327),  # 45
    (886.78, 23.9, None),  # 46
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
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
