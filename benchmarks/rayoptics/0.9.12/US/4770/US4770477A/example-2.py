"""Lithography lens for 5:1 reduction, NA 0.35, two glasses, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 404.7  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 606.10242  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-2379.7768, 15.24, 1.469617),  # 1
    (-302.06696, 0.0, None),
    (296.89552, 15.24, 1.469617),
    (-1254.16564, 2.54, None),
    (122.38228, 17.78, 1.469617),  # 5
    (330.49718, 3.16992, None),
    (65.83934, 21.41474, 1.469617),
    (47.92218, 18.69186, None),
    (-179.12334, 7.62, 1.606678),
    (90.87866, 49.05502, None),  # 10
    (-54.49316, 7.62, 1.469617),
    (-65.00876, 2.54, None),
    (616.02366, 31.75, 1.469617),
    (-114.56162, 2.54, None),
    (174.21098, 40.64, 1.469617),  # 15
    (-131.09702, 1.78308, None),
    (-128.88976, 5.08, 1.606678),
    (107.27944, 2.54, None),
    (114.92484, 35.56, 1.469617),
    (-188.29782, 2.54, None),  # 20
    (97.88652, 31.75, 1.469617),
    (-350.18472, 4.79552, None),
    (80.86344, 13.39088, 1.469617),
    (110.78972, 10.46988, None),
    (58.82894, 6.35, 1.469617),  # 25
    (42.2529, 30.58414, None),
    (-57.85866, 3.81, 1.606678),
    (-117.78742, 15.2527, None),  # 28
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
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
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
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
print(json.dumps(out))
