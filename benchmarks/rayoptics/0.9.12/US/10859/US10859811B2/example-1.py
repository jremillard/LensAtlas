"""Relay lens of a rigid endoscope, 8 lenses, NA 0.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 1.692  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (4.3492, 3.4484, 1.88815),  # 1
    (-2.3878, 0.9814, 1.67718),
    (1.5712, 0.6227, None),
    (2.8873, 3.5804, 1.49846),
    (-1.6244, 0.6768, 1.51825),  # 5
    (-3.3614, 0.1692, None),
    (0.0, 0.1692, None),
    (3.3614, 0.6768, 1.51825),
    (1.6244, 3.5804, 1.49846),
    (-2.8873, 0.6227, None),  # 10
    (-1.5712, 0.9814, 1.67718),
    (2.3878, 3.4484, 1.88815),
    (-4.3492, 1.692, None),  # 13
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
