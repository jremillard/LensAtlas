"""Relay of a projector with a curved mirror, 1:1, table 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 0.5  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 3.0, 1.510452),  # 1
    (0.0, 2.54, None),
    (0.0, 30.0, 1.518722),
    (0.0, 5.0, None),
    (289.85, 16.0, 1.655687),  # 5
    (-97.579, 17.11, None),
    (176.861, 12.3, 1.518722),
    (-132.09, 24.22, None),
    (-1112.0, 15.0, 1.550987),
    (155.641, 14.76, None),  # 10
    (-128.878, -14.76, "mirror"),
    (155.641, -15.0, 1.550987),
    (-1112.0, -24.22, None),
    (-132.09, -12.3, 1.518722),
    (176.861, -17.11, None),  # 15
    (-97.579, -16.0, 1.655687),
    (289.85, -5.0, None),
    (0.0, -30.0, 1.518722),
    (0.0, -2.54, None),
    (0.0, -3.0, 1.510452),  # 20
    (0.0, -0.5, None),  # 21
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
print(json.dumps(out))
