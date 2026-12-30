"""Copying system for microcircuits, 1:1, F/2, with one common center, figure 13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 2.5  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-2.5, 0.9665, 1.5),  # 1
    (-3.4665, 2.2446, None),
    (-5.7111, -2.2446, "mirror"),
    (-3.4665, -0.9665, 1.5),
    (-2.5, -0.1303, None),  # 5
    (-2.3697, 0.1303, "mirror"),
    (-2.5, 0.9665, 1.5),
    (-3.4665, 2.2446, None),
    (-5.7111, -2.2446, "mirror"),
    (-3.4665, -0.9665, 1.5),  # 10
    (-2.5, -2.5, None),  # 11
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
