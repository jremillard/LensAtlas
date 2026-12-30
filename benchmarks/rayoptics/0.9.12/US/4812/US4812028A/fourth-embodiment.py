"""Reducing lens with 4 mirrors and equal centers, 2.25 times, study. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 66.667  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-66.667, 24.242, 1.5),  # 1
    (-90.909, 96.591, None),
    (-187.5, -96.591, "mirror"),
    (-90.909, -24.242, 1.5),
    (-66.667, 24.242, "mirror"),  # 5
    (-90.909, 96.591, None),
    (-187.5, -96.591, "mirror"),
    (-90.909, -90.909, 1.5),
    (0.0, -40.0, None),
    (40.0, -10.0, 1.5),  # 10
    (50.0, -100.0, None),
    (150.0, 100.0, "mirror"),
    (50.0, 50.0, 1.5),
    (0.0, 0.0, None),  # 14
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
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
