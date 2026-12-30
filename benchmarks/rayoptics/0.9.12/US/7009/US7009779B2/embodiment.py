"""Macro lens down to life size, 45.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d14, d18
    1: (1e10, 0.8959, 42.203),
    2: (56.9, 18.906, 60.213),
}


def rows(d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (31.6199, 1.5, 1.6968),  # 1
        (16.7527, 5.5085, None),
        (35.0056, 3.0, 1.71736),
        (112.245, 1.0, None),
        (21.0899, 3.8, 1.72),  # 5
        (-113.6018, 1.0, None),
        (-236.0144, 1.5, 1.62004),
        (16.2037, 4.0, None),
        (0.0, 4.0, None),
        (-18.5743, 2.0, 1.71736),  # 10
        (43.759, 5.0, 1.72),
        (-19.9225, 0.2, None),
        (77.1221, 3.5, 1.7725),
        (-69.501, d14, None),
        (102.0026, 1.0, 1.6968),  # 15
        (36.4508, 1.3, None),
        (160.8567, 3.0, 1.64769),
        (-160.8567, d18, None),  # 18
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
lens = build(table)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
