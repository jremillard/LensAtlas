"""Viewfinder with relay lens for a single-lens reflex camera, 11 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 0.83  # no value depends on it
DISTANCE = 0.5  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 2.0, 1.51633),  # 1
    (-20.0, 1.5, None),
    (0.0, 28.0, 1.51633),
    (0.0, 1.5, None),
    (37.4745, 2.2, 1.7725),  # 5
    (-33.581, 0.15, None),
    (6.175, 2.5, 1.6968),
    (5.047, 4.2, None),
    (-5.6973, 0.8, 1.84666),
    (8697.76, 0.6, None),  # 10
    (-28.6573, 3.9, 1.62299),
    (-8.2537, 0.15, None),
    (51.1909, 3.8, 1.7725),
    (-17.32, 39.33, None),
    (0.0, 26.44, None),  # 15
    (76.078, 3.4, 1.6968),
    (-36.474, 0.15, None),
    (23.464, 3.2, 1.60311),
    (163.09, 0.15, None),
    (13.366, 5.7, 1.60311),  # 20
    (-49.852, 1.0, 1.72825),
    (9.368, 18.0, None),
    (0.0, 0.0, None),  # 23
]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
out["f_field"] = focal_length(build(ROWS[0:2]))
out["f_relay"] = focal_length(build(ROWS[4:14]))
out["f_eye"] = focal_length(build(ROWS[15:22]))
lens = build(ROWS, distance=DISTANCE)
out["m_relay"] = abs(magnification(lens))
print(json.dumps(out))
