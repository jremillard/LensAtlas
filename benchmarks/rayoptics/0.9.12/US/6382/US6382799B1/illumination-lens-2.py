"""Lens for a micromirror projector: condenser that images the end of a light rod on the panel, magnification 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 16.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-64.315, 4.5, 1.7725),  # 1
    (-22.913, 9.9, None),
    (-182.799, 4.5, 1.7725),
    (-43.896, 18.8, None),
    (0.0, 0.0, None),  # 5
    (155.336, 3.1, 1.80518),
    (29.603, 10.0, 1.62041),
    (-63.674, 260.0, None),
    (95.098, 6.5, 1.7725),
    (0.0, 10.0, None),  # 10
    (0.0, 22.273, 1.5168),
    (0.0, 24.602, 1.5168),
    (0.0, 15.958, None),
    (0.0, 3.08, 1.50847),
    (0.0, 2.602065, None),  # 15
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
print(json.dumps(out))
