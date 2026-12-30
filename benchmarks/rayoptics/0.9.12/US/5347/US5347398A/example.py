"""Lens that projects a flat mask onto a strongly curved surface, 1/5 size. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.92  # no value depends on it
DISTANCE = 75.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (87.98, 3.2, 1.5168),  # 1
    (-27.53, 0.16, None),
    (21.43, 3.2, 1.5168),
    (-49.38, 0.8, None),
    (-17.38, 1.6, 1.6727),  # 5
    (-53.82, 4.8, None),
    (45.0, 1.6, 1.6727),
    (23.15, 0.8, None),
    (28.5, 3.2, 1.5168),
    (-28.5, 0.16, None),  # 10
    (24.06, 3.2, 1.5168),
    (-24.06, 2.7, None),
    (0.0, 9.0, 1.5168),
    (-9.01, 0.0, None),
    (-9.01, 0.0, None),  # 15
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["f"] = None  # this program cannot calculate it
print(json.dumps(out))
