"""Telecentric lens for magnifications 0.5 to 2, sixth embodiment. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d10, d16
    1: (32.11, 15.15, 242.79, 138.085),
    2: (83.607, 40.16, 166.75, 137.618),
    3: (123.617, 90.45, 90.45, 123.618),
    4: (137.558, 166.76, 40.08, 83.737),
    5: (138.085, 242.79, 15.15, 32.11),
}


def rows(d6, d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-1000.0, 8.0, 1.6779),  # 1
        (-48.5, 3.0, 1.7495),
        (-105.5, 0.5, None),
        (200.0, 3.0, 1.7495),
        (60.0, 8.0, 1.6779),  # 5
        (-262.0, d6, None),
        (-107.55, 2.0, 1.52682),
        (49.5, 8.0, 1.60717),
        (-49.5, 2.0, 1.52682),
        (107.55, d10, None),  # 10
        (262.0, 8.0, 1.6779),
        (-60.0, 3.0, 1.7495),
        (-200.0, 0.5, None),
        (105.5, 3.0, 1.7495),
        (48.5, 8.0, 1.6779),  # 15
        (1000.0, d16, None),  # 16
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_4"] = magnification(lens)
out["image_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_5"] = magnification(lens)
out["image_5"] = focus(lens)
print(json.dumps(out))
