"""Relay module of a disposable endoscope, all plastic, no rods, 1:1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 12.433  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-2206.0, 1.0, 1.590081),  # 1
    (-24.2712, 29.537, None),
    (31.9766, 1.0, 1.493795),
    (-13.8659, 0.127, None),
    (-13.7739, 1.0, 1.59501),  # 5
    (-47.7703, 16.732, None),
    (47.7703, 1.0, 1.59501),
    (13.7739, 0.127, None),
    (13.8659, 1.0, 1.493795),
    (-31.9766, 29.537, None),  # 10
    (24.2712, 1.0, 1.590081),
    (2206.0, 12.433, None),  # 12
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
out["bf"] = focus(lens)
out["m"] = magnification(lens)
print(json.dumps(out))
