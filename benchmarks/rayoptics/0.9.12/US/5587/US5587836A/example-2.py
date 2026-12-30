"""Relay lens for a head-mounted display, 1.18 and 0.82 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 25.72  # of the object

POSITIONS = {  # d2, d8
    1: (23.346, 26.329),
    2: (49.575, 0.1),
}


def rows(d2, d8):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-343.355, 6.0, 1.6968),  # 1
        (-43.237, d2, None),
        (28.365, 10.0, 1.6968),
        (-115.021, 8.429, None),
        (-29.549, 5.0, 1.5487),  # 5
        (13.535, 13.18, None),
        (200.0, 18.145, 1.6968),
        (-27.43, d8, None),
        (176.339, 3.0, 1.6398),
        (24.047, 22.0, 1.5163),  # 10
        (-50.384, 51.008, None),  # 11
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["magnification_2"] = magnification(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
