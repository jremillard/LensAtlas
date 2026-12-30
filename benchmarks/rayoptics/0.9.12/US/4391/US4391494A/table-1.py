"""Wynne-Dyson 1x stepper lens, NA 0.30, field radius 16.8 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 435.8  # nm
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 1.79  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 26.8, 1.665386),  # 1
    (0.0, 10.02, 1.529831),
    (-35.0, 37.6, 1.672503),
    (-74.95, 189.37, None),
    (-264.0, -189.37, "mirror"),  # 5
    (-74.95, -37.6, 1.672503),
    (-35.0, -10.02, 1.529831),
    (0.0, -26.8, 1.665386),
    (0.0, -1.79, None),  # 9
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
out["magnification"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
