"""Stepper lens 1/5x, NA 0.48, for 248 nm, all silica with a Fresnel lens for the color. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 120.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (702.715, 13.388428, 1.50838),  # 1
    (-412.05344, 0.1, None),
    (287.93567, 10.0, 1.50838),
    (121.2741, 9.174659, None),
    (383.42582, 10.0, 1.50838),  # 5
    (146.23108, 27.269701, None),
    (287.4464, 16.320602, 1.50838),
    (-413.99164, 0.1, None),
    (220.91743, 15.779223, 1.50838),
    (-924.03021, 0.1, None),  # 10
    (169.88925, 31.676503, 1.50838),
    (-268.54719, 0.1, None),
    (-8604.06718, 10.0, 1.50838),
    (65.40354, 18.43789, None),
    (-146.49874, 10.0, 1.50838),  # 15
    (92.1198, 0.845321, None),
    (96.26337, 10.0, 1.50838),
    (143.7054, 61.243443, None),
    (247.95518, 16.399016, 1.50838),
    (-288.09993, 0.1, None),  # 20
    (3429.89125, 9.996194, 1.50838),
    (-471.14586, 71.258955, None),
    (-1631.6253, 10.0, 1.50838),
    (140.1234, 20.088173, None),
    (-90.29431, 36.141002, 1.50838),  # 25
    (-1014.0096, 10.514704, None),
    (-252.97273, 17.56028, 1.50838),
    (-142.68857, 0.1, None),
    (1597.79878, 27.236473, 1.50838),
    (-168.48984, 0.1, None),  # 30
    (319.38449, 20.481812, 1.50838),
    (-1178.90075, 0.1, None),
    (5650000.0, 0.0, 10001.0),
    (0.0, 0.1, None),
    (150.50571, 23.320296, 1.50838),  # 35
    (508.80969, 0.1, None),
    (112.91401, 50.0, 1.50838),
    (90.23504, 15.038476, None),
    (594.95644, 10.0, 1.50838),
    (181.42134, 0.1, None),  # 40
    (109.7464, 21.879753, 1.50838),
    (68.31087, 3.950723, None),
    (101.99838, 35.171066, 1.50838),
    (67.7517, 0.1, None),
    (52.2553, 14.318985, 1.50838),  # 45
    (-200.48137, 1.308322, None),
    (-132.18925, 8.0, 1.50838),
    (-295.06153, 12.00012, None),  # 48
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
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
