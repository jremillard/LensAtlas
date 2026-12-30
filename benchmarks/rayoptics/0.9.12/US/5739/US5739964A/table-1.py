"""Wynne-Dyson projection system for flat panel displays, same size, NA 0.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 436.0  # nm
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 15.173  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 120.1329, 1.665399),  # 1
    (0.0, 26.1855, 1.529857),
    (-125.9625, 143.5505, 1.672503),
    (-280.7935, 727.8927, None),
    (-1010.6241, -727.8927, "mirror"),  # 5
    (-280.7935, -143.5505, 1.672503),
    (-125.9625, -26.1855, 1.529857),
    (0.0, -101.7174, 1.665399),  # 8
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
out["bf"] = focus(lens)
print(json.dumps(out))
