"""Zoom lens for reproduction, magnification -0.1890 to -0.3780. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 12
EPD = 1.0  # no value depends on it
DISTANCE = 2.0  # of the object

POSITIONS = {  # d2, d6, d20, d22
    1: (232.9812, 28.895, 17.9788, 1.199622),
    2: (237.8757, 14.705, 27.2733, 1.199495),
    3: (232.9918, 1.806, 45.0522, 1.200409),
}


def rows(d2, d6, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (0.0, 3.0, 1.52428),  # 1
        (0.0, d2, None),
        (-267.8331, 1.2, 1.77651),
        (31.1151, 4.4, None),
        (37.1492, 3.4, 1.67765),  # 5
        (175.9009, d6, None),
        (40.8315, 2.5, 1.84503),
        (-91.0419, 0.1, None),
        (22.7155, 4.2, 1.49926),
        (-45.9596, 1.2, 1.80945),  # 10
        (34.2655, 1.0, None),
        (0.0, 5.35, None),
        (28.6194, 1.2, 1.75455),
        (18.2542, 13.5, None),
        (223.7545, 3.4, 1.62287),  # 15
        (-36.3454, 15.0, None),
        (-22.6389, 3.0, 1.58482),
        (-20.1673, 2.5, None),
        (-23.0902, 1.2, 1.48914),
        (-165.6851, d20, None),  # 20
        (0.0, 0.8, 1.52428),
        (0.0, d22, None),  # 22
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
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["magnification_1"] = magnification(lens)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["magnification_2"] = magnification(lens)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["magnification_3"] = magnification(lens)
out["image_3"] = focus(lens)
print(json.dumps(out))
