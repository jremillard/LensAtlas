"""Relay lens of a rigid endoscope, 8 lenses, NA 0.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 5.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (20.297, 33.84, 1.69895),  # 1
    (-54.889, 0.65, None),
    (21.275, 3.82, 1.497),
    (-11.733, 0.8, 1.63387),
    (-10.985, 2.7, 1.883),  # 5
    (-25.624, 2.05, None),
    (0.0, 2.05, None),
    (25.624, 2.7, 1.883),
    (10.985, 0.8, 1.63387),
    (11.733, 3.82, 1.497),  # 10
    (-21.275, 0.65, None),
    (54.889, 33.84, 1.69895),
    (-20.297, 5.0, None),  # 13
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
out["image"] = focus(lens)
print(json.dumps(out))
