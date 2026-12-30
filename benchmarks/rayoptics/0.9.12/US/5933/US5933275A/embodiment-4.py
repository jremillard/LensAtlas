"""Relay lens system for an endoscope, 1:1, numerical aperture 0.097. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it
DISTANCE = 4.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (18.929, 43.7, 1.62004),  # 1
    (0.0, 2.657, None),
    (30.2291, 3.0, 1.883),
    (-30.2291, 2.657, None),
    (0.0, 43.7, 1.62004),  # 5
    (-18.929, 4.0, None),
    (0.0, 4.0, None),
    (18.929, 43.7, 1.62004),
    (0.0, 2.657, None),
    (30.2291, 3.0, 1.883),  # 10
    (-30.2291, 2.657, None),
    (0.0, 43.7, 1.62004),
    (-18.929, 4.0, None),
    (0.0, 4.0, None),
    (18.929, 43.7, 1.62004),  # 15
    (0.0, 2.0, 1.56384),
    (-6.356, 1.0, 1.76182),
    (-12.8029, 3.2357, None),
    (12.8029, 1.0, 1.76182),
    (6.356, 2.0, 1.56384),  # 20
    (0.0, 43.7, 1.62004),
    (-18.929, 4.0, None),  # 22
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
