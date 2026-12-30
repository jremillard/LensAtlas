"""Copying lens 1:1, 10 elements, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.4  # no value depends on it
DISTANCE = 0.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3, 1.5168),  # 1
    (0.0, 9.74, None),
    (5.6335, 1.195, 1.6516),
    (-42.35, 0.05, None),
    (3.485, 1.175, 1.6516),  # 5
    (22.772, 0.25, 1.6134),
    (2.0797, 0.12, None),
    (3.1449, 1.057, 1.62041),
    (-3.326, 0.25, 1.6134),
    (3.0877, 0.0945, None),  # 10
    (0.0, 0.0945, None),
    (-3.0877, 0.25, 1.6134),
    (3.326, 1.057, 1.62041),
    (-3.1449, 0.12, None),
    (-2.0797, 0.25, 1.6134),  # 15
    (-22.772, 1.175, 1.6516),
    (-3.48, 0.05, None),
    (42.35, 1.195, 1.6516),
    (-5.6335, 10.00955, None),  # 19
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
