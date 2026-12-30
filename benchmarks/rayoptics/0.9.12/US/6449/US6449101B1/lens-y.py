"""Zoom projection lens with a long back focus, F/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2000.0  # of the object

POSITIONS = {  # d6, d10, d16
    1: (7.55, 13.89, 4.32),
    2: (41.01, 4.93, 8.63),
}


def rows(d6, d10, d16):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (77.36, 10.13, 1.729),  # 1
        (452.01, 0.0, None),
        (63.34, 3.77, 1.804),
        (32.23, 9.61, None),
        (3836.59, 2.1, 1.729),  # 5
        (36.72, d6, None),
        (-226.55, 5.5, 1.816),
        (-56.39, 0.0, None),
        (-204.82, 2.1, 1.606),
        (37.76, d10, None),  # 10
        (162.5, 2.1, 1.532),
        (30.22, 0.82, None),
        (34.2, 9.59, 1.75),
        (-86.49, 3.59, None),
        (-31.03, 10.0, 1.439),  # 15
        (-52.75, d16, None),
        (-74.88, 9.38, 1.487),
        (-34.99, 39.15, None),
        (219.55, 7.36, 1.487),
        (-30.17, 0.0, None),  # 20
        (-30.17, 2.1, 1.835),
        (60.55, 0.0, None),
        (60.55, 7.87, 1.487),
        (-54.71, 0.0, None),
        (110.22, 8.23, 1.487),  # 25
        (-46.7, 5.28, None),
        (56.93, 10.0, 1.487),
        (302.99, 40.55441, None),  # 28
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["image_shift"] = focus(lens)
print(json.dumps(out))
