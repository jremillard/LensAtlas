"""Lithography lens with a concave mirror and two images for 193 nm, NA 0.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 52
EPD = 1.0  # no value depends on it
DISTANCE = 33.7  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (115.59, 24.0, 1.561),  # 1
    (206.01, 3.0, None),
    (82.23, 15.0, 1.561),
    (64.61, 51.0, None),
    (-65.23, 6.0, 1.561),  # 5
    (-487.74, 6.0, None),
    (-187.92, 36.0, 1.561),
    (-85.94, 24.0, None),
    (256.51, 42.0, 1.561),
    (-210.33, 7.0, None),  # 10
    (-296.05, 30.0, 1.561),
    (-182.85, 6.0, None),
    (176.46, 13.4, 1.561),
    (87.59, 36.0, None),
    (-72.74, 18.0, 1.561),  # 15
    (-182.58, 3.0, None),
    (292.35, 36.1, 1.561),
    (-177.49, 17.6, None),
    (-204.01, 30.0, 1.561),
    (-157.05, 87.0, None),  # 20
    (-277.13, 27.0, 1.561),
    (-163.85, 64.8, None),
    (318.99, 24.0, 1.561),
    (-732.51, 26.8, None),
    (-115.97, 18.0, 1.561),  # 25
    (-335.19, 12.0, None),
    (-827.23, 33.0, 1.561),
    (-159.61, 3.0, None),
    (93.92, 24.0, 1.561),
    (1239.44, 105.0, None),  # 30
    (0.0, 195.8, None),
    (-78.74, 8.5, 1.561),
    (-200.63, 5.1, None),
    (-124.83, -5.1, "mirror"),
    (-200.63, -8.5, 1.561),  # 35
    (-78.74, -195.8, None),
    (0.0, -30.0, None),
    (-4302.84, -18.0, 1.561),
    (160.56, -3.0, None),
    (-111.38, -18.0, 1.561),  # 40
    (1676.43, -3.0, None),
    (-977.92, -21.0, 1.561),
    (-102.28, -12.0, None),
    (988.64, -28.2, 1.561),
    (117.27, -30.4, None),  # 45
    (-251.58, -18.0, 1.561),
    (351.71, -3.0, None),
    (-186.32, -18.0, 1.561),
    (-731.15, -27.0, None),
    (205.32, -16.8, 1.561),  # 50
    (482.46, -60.5, None),
    (481.92, -24.7, 1.561),
    (142.39, -9.0, None),
    (92.11, -20.2, 1.561),
    (133.33, -1.5, None),  # 55
    (-207.89, -24.0, 1.561),
    (204.01, -1.5, None),
    (-60.36, -17.1, 1.561),
    (-49.08, -9.0, None),
    (-55.94, -27.0, 1.561),  # 60
    (-420.19, -1.5, None),
    (-39.71, -11.2, 1.561),
    (-36.46, -21.0, None),  # 63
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
