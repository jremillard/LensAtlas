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
    1: (7.0, 11.0, 12.65),
    2: (39.17, 5.03, 17.25),
}


def rows(d6, d10, d16):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (81.54, 10.07, 1.729),  # 1
        (681.41, 0.0, None),
        (72.09, 3.18, 1.804),
        (34.67, 8.54, None),
        (331.57, 2.1, 1.729),  # 5
        (32.26, d6, None),
        (-8849.16, 6.41, 1.816),
        (-67.01, 3.29, None),
        (-316.34, 2.1, 1.606),
        (30.82, d10, None),  # 10
        (183.78, 2.1, 1.532),
        (40.09, 1.42, None),
        (55.75, 8.64, 1.75),
        (-78.09, 1.37, None),
        (-55.1, 10.0, 1.439),  # 15
        (-122.71, d16, None),
        (-113.4, 10.0, 1.487),
        (-35.2, 57.14, None),
        (75.84, 9.33, 1.487),
        (-48.81, 0.0, None),  # 20
        (-48.81, 2.1, 1.835),
        (41.65, 0.0, None),
        (41.65, 10.07, 1.487),
        (-51.48, 0.0, None),
        (45.9, 10.0, 1.487),  # 25
        (-103.46, 47.78117, None),  # 26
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
