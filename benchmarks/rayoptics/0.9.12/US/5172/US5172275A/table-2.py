"""Relay for a film scanner, sharp for all colors, 1 to 0.728, NA 0.1374 at the film. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it
DISTANCE = 30.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 29.05, 1.5168),  # 1
    (0.0, 48.58, None),
    (0.0, 4.0, 1.5168),
    (0.0, 6.0, None),
    (-37.5865, 5.0, 1.65412),  # 5
    (80.1994, 9.88, 1.50137),
    (-51.1244, 1.0, None),
    (103.021, 8.7, 1.58599),
    (-76.5635, 1.33, None),
    (56.9611, 10.05, 1.58599),  # 10
    (117.738, 1.0, None),
    (47.9976, 7.83, 1.48656),
    (-77.408, 1.43, None),
    (-72.1304, 9.87, 1.55836),
    (28.3067, 2.86, None),  # 15
    (0.0, 2.86, None),
    (-28.3067, 9.87, 1.55836),
    (72.1304, 1.43, None),
    (77.408, 7.83, 1.48656),
    (-47.9976, 1.0, None),  # 20
    (-148.567, 5.56, 1.58599),
    (-59.4914, 1.11, None),
    (71.015, 12.71, 1.58599),
    (-111.36, 7.5, None),
    (43.2192, 10.0, 1.50137),  # 25
    (-66.2266, 9.16, 1.65412),
    (31.7598, 6.0, None),
    (0.0, 4.0, 1.5168),
    (0.0, 44.4, None),  # 29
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
out["m"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
