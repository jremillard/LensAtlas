"""Symmetrical wide copier lens with even light, f/10, ten elements, table A. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it
DISTANCE = 262.643  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (100.774602, 6.582286, 1.6727),  # 1
    (125.402157, 0.1, None),
    (62.082748, 5.0, 1.60311),
    (33.350284, 30.06885, None),
    (52.117483, 6.975, 1.834),  # 5
    (88.610023, 1.077705, None),
    (254.540522, 3.035434, 1.6727),
    (46.407658, 14.696875, 1.60729),
    (0.0, 1.0, None),
    (0.0, 1.0, None),  # 10
    (0.0, 14.696875, 1.60729),
    (-46.407658, 3.035434, 1.6727),
    (-254.540522, 1.077705, None),
    (-88.610023, 6.975, 1.834),
    (-52.117483, 30.06885, None),  # 15
    (-33.350284, 5.0, 1.60311),
    (-62.082748, 0.1, None),
    (-125.402157, 6.582286, 1.6727),
    (-100.774602, 262.6423, None),  # 19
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
