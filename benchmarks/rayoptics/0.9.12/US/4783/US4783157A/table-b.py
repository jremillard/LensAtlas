"""Symmetrical wide copier lens with even light, f/10, ten elements, table B. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it
DISTANCE = 257.417  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (67.436112, 6.582286, 1.6727),  # 1
    (80.307693, 0.1, None),
    (68.98133, 2.4, 1.60311),
    (35.845191, 38.233828, None),
    (62.091592, 6.975, 1.834),  # 5
    (128.83068, 0.803556, None),
    (447.534231, 3.035434, 1.6727),
    (50.443979, 14.696875, 1.60729),
    (0.0, 1.0, None),
    (0.0, 1.0, None),  # 10
    (0.0, 14.696875, 1.60729),
    (-50.443979, 3.035434, 1.6727),
    (-447.534231, 0.803556, None),
    (-128.83068, 6.975, 1.834),
    (-62.091592, 38.233828, None),  # 15
    (-35.845191, 2.4, 1.60311),
    (-68.98133, 0.1, None),
    (-80.307693, 6.582286, 1.6727),
    (-67.436112, 257.4178, None),  # 19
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
out["total"] = None  # this program cannot calculate it
print(json.dumps(out))
