"""Telecentric lens for magnifications 0.5 to 2, fifth embodiment. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d10, d16
    1: (90.522, 41.14, 191.71, 141.642),
    2: (141.6, 90.9, 90.9, 141.614),
    3: (141.642, 191.711, 41.14, 90.521),
}


def rows(d6, d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-500.0, 8.0, 1.6779),  # 1
        (-45.7, 3.0, 1.7495),
        (-96.0, 0.5, None),
        (162.5, 3.0, 1.7495),
        (57.3, 8.0, 1.6779),  # 5
        (-400.0, d6, None),
        (-71.7, 2.0, 1.52682),
        (33.0, 8.0, 1.60717),
        (-33.0, 2.0, 1.52682),
        (71.7, d10, None),  # 10
        (400.0, 8.0, 1.6779),
        (-57.3, 3.0, 1.7495),
        (-162.5, 0.5, None),
        (96.0, 3.0, 1.7495),
        (45.7, 8.0, 1.6779),  # 15
        (500.0, d16, None),  # 16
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
