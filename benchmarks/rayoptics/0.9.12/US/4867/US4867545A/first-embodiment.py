"""Telecentric lens for magnifications around 1, NA 0.068, first embodiment. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 51.16  # of the object

POSITIONS = {  # d3, d7, d10
    1: (73.8, 93.8, 51.49),
    2: (83.8, 83.8, 51.16),
    3: (93.8, 73.8, 51.43),
}


def rows(d3, d7, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (42.4, 16.0, 1.564),  # 1
        (-24.8, 3.2, 1.744),
        (-232.0, d3, None),
        (92.8, 1.6, 1.67),
        (24.8, 8.0, 1.623),  # 5
        (-24.8, 1.6, 1.67),
        (-92.8, d7, None),
        (232.0, 3.2, 1.744),
        (24.8, 16.0, 1.564),
        (-42.4, d10, None),  # 10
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
