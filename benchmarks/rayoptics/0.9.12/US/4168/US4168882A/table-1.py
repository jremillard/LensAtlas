"""Rod lens relay for an endoscope, magnification 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 6.7906  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (12.752, 28.179, 1.5168),  # 1
    (-5.36, 0.248, 1.68893),
    (-9.528, 0.312, None),
    (5.87, 4.327, 1.5168),
    (4.075, 0.512, None),  # 5
    (-4.075, 4.327, 1.5168),
    (-5.87, 0.312, None),
    (9.528, 0.248, 1.68893),
    (5.36, 28.179, 1.5168),
    (-12.752, 6.7907, None),  # 10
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
