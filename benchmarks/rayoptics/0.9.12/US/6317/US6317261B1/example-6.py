"""Microscope objective for phase contrast 10x/0.45, 20 mm, with its tube lens. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 0.17  # of the object
OBJECT_INDEX = 1.5222

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 4.2, None),  # 1
    (-10.059, 13.29, 1.8041),
    (-13.053, 0.3, None),
    (23.466, 4.5, 1.4978),
    (-19.9, 0.2, None),  # 5
    (15.451, 4.27, 1.4339),
    (-16.087, 7.25, 1.6727),
    (11.863, 4.7, None),
    (-7.017, 1.65, 1.6127),
    (94.422, 7.0, 1.5932),  # 10
    (-12.305, 0.2, None),
    (209.577, 4.2, 1.7408),
    (-24.512, 0.5, None),
    (-49.165, 2.0, 1.744),
    (22.005, 5.0, 1.4978),  # 15
    (-50.715, 100.0, None),
    (75.043, 5.1, 1.6228),
    (-75.043, 2.0, 1.7495),
    (1600.58, 7.5, None),
    (50.256, 5.1, 1.6676),  # 20
    (-84.541, 1.8, 1.6127),
    (36.911, 10.0, None),
    (0.0, 30.0, 1.5688),
    (0.0, 139.31, None),  # 24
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
lens = build(ROWS, distance=DISTANCE, front=OBJECT_INDEX)
out["magnification"] = magnification(lens)
out["fo"] = focal_length(build(ROWS[1:16]))
out["ft"] = focal_length(build(ROWS[16:24]))
out["bft"] = None  # this program cannot calculate it
print(json.dumps(out))
