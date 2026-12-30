"""Lithography lens for 193 nm with one concave mirror, 4 times smaller, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 22  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2.2  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (35.81, 8.0, 1.561),  # 1
    (59.46, 12.6, None),
    (356.73, 6.0, 1.561),
    (30.2, 11.7, None),
    (41.51, 8.0, 1.561),  # 5
    (-300.87, 7.3, None),
    (-79.79, 6.0, 1.561),
    (50.6, 221.9, None),
    (-110.93, 10.0, 1.561),
    (-226.62, 6.0, None),  # 10
    (-126.76, -6.0, "mirror"),
    (-226.62, -10.0, 1.561),
    (-110.93, -119.9, None),
    (31.41, -8.0, 1.561),
    (28.37, -1.0, None),  # 15
    (76.17, -6.0, 1.561),
    (38.1, -1.0, None),
    (-130.38, -8.0, 1.561),
    (122.63, -1.0, None),
    (-76.08, -9.4, 1.561),  # 20
    (-61.43, -34.9, None),
    (-172.92, -8.0, 1.561),
    (139.74, -1.0, None),
    (-148.11, -8.0, 1.561),
    (277.55, -2.6, None),  # 25
    (68.13, -7.5, 1.561),
    (144.78, -0.3, None),
    (-111.88, -11.0, 1.561),
    (244.49, -0.5, None),
    (-78.03, -11.0, 1.561),  # 30
    (-335.3, -5.0, None),
    (89.48, -9.0, 1.561),
    (178.22, -3.0, None),
    (-61.88, -8.0, 1.561),
    (734.75, -5.0, None),  # 35
    (-47.13, -6.0, 1.561),
    (-22.27, -2.0, None),
    (-26.01, -8.5, 1.561),
    (-208.27, -3.0, None),
    (-18.76, -5.0, 1.561),  # 40
    (-15.39, -11.9, None),  # 41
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
