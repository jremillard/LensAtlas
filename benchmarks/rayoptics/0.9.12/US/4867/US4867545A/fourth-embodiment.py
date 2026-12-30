"""Telecentric lens for magnifications around 1, NA 0.1, fourth embodiment. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d9, d14
    1: (75.97, 7.6, 96.0, 103.14),
    2: (80.55, 60.8, 60.8, 80.55),
    3: (103.14, 96.0, 7.6, 75.97),
}


def rows(d5, d9, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (103.6, 10.0, 1.734),  # 1
        (-154.0, 0.4, None),
        (51.0, 18.0, 1.62),
        (-60.0, 4.0, 1.75),
        (40.6, d5, None),  # 5
        (109.0, 2.0, 1.624),
        (38.0, 10.0, 1.589),
        (-38.0, 2.0, 1.624),
        (-109.0, d9, None),
        (-40.6, 4.0, 1.75),  # 10
        (60.0, 18.0, 1.62),
        (-51.0, 0.4, None),
        (154.0, 10.0, 1.734),
        (-103.6, d14, None),  # 14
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
print(json.dumps(out))
