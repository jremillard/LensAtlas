"""Projector lens 20 times whose lenses shift to straighten a tilted picture. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 77.408  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (164.48982, 11.2, 1.693501),  # 1
    (-187.4162, 0.15, None),
    (48.82848, 10.6, 1.712995),
    (97.82147, 0.15, None),
    (45.68793, 10.8, 1.693501),  # 5
    (88.23173, 1.7, None),
    (146.12539, 4.4, 1.728249),
    (24.25206, 27.6, None),
    (0.0, 16.35, None),
    (-53.81325, 1.8, 1.698947),  # 10
    (0.0, 2.3, None),
    (0.0, 6.7, 1.806098),
    (-44.44294, 2105.14, None),  # 13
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
out["magnification_G1"] = magnification(lens)
out["magnification_G2"] = magnification(lens)
out["magnification_G3"] = magnification(lens)
out["magnification_G4"] = magnification(lens)
out["magnification_G5"] = magnification(lens)
out["magnification_G6"] = magnification(lens)
print(json.dumps(out))
