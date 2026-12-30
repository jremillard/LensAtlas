"""Relay lens of a rigid endoscope, 8 lenses, NA 0.1246. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 1.3469  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (5.5824, 3.8133, 2.01169),  # 1
    (-4.3058, 0.6304, 1.62409),
    (2.0846, 0.4326, None),
    (3.3001, 4.594, 1.43985),
    (-1.6484, 0.3877, 1.51825),  # 5
    (-2.8785, 0.0852, None),
    (0.0, 0.0852, None),
    (2.8785, 0.3877, 1.51825),
    (1.6484, 4.594, 1.43985),
    (-3.3001, 0.4326, None),  # 10
    (-2.0846, 0.6304, 1.62409),
    (4.3058, 3.8133, 2.01169),
    (-5.5824, 1.3469, None),  # 13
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
out["TL"] = None  # this program cannot calculate it
print(json.dumps(out))
