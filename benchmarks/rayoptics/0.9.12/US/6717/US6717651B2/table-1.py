"""Relay lens for the field stop of a wafer stepper, 13 elements, magnification -4, 248 nm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 30.72  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-68.55, 13.81, 1.50834),  # 1
    (-40.75, 18.11, None),
    (-39.48, 55.0, 1.50834),
    (-75.55, 1.0, None),
    (-1988.7, 43.85, 1.50834),  # 5
    (-150.26, 2.0, None),
    (160.42, 38.48, 1.50834),
    (2663.74, 43.07, None),
    (228.98, 45.0, 1.50834),
    (115.51, 28.67, None),  # 10
    (0.0, 1.5, 1.50834),
    (0.0, 69.45, None),
    (-78.85, 37.23, 1.50834),
    (-111.96, 1.06, None),
    (508.91, 55.65, 1.50834),  # 15
    (-890.32, 36.53, None),
    (196.4, 35.0, 1.50834),
    (2086.2, 2.57, None),
    (149.03, 12.67, 1.50834),
    (117.09, 327.91, None),  # 20
    (85.54, 27.87, 1.50834),
    (308.07, 16.73, None),
    (-245.82, 8.6, 1.50834),
    (79.72, 45.0, None),
    (-56.7, 20.0, 1.50834),  # 25
    (-63.89, 1.31, None),
    (331.68, 18.0, 1.50834),
    (-313.87, 114.39, None),  # 28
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
