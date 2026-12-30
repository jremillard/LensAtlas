"""Projection television lens with field lens, 13.5 mm F/2.4, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 0.68  # no value depends on it
DISTANCE = 1118.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (68.07931, 1.199998, 1.7225),  # 1
    (48.69936, 9.652649, None),
    (65.43887, 1.199995, 1.80645),
    (46.01268, 11.66961, None),
    (88.95522, 11.28888, 1.78472),  # 5
    (-369.6945, 2.252814, None),
    (74.67734, 6.358819, 1.6228),
    (25.00916, 14.52073, None),
    (-72.6193, 1.199957, 1.518229),
    (38.62474, 18.87486, None),  # 10
    (169.8991, 10.34046, 1.61765),
    (-38.64463, 0.1999944, None),
    (1655.198, 1.199997, 1.603112),
    (25.3659, 25.58402, None),
    (52.17227, 13.7382, 1.7552),  # 15
    (-274.212, 5.313874, None),
    (-50.31065, 25.00001, 1.568832),
    (-43.98929, 5.715987, None),
    (-66.74684, 7.933292, 1.78472),
    (36.74598, 5.215749, 1.5168),  # 20
    (-47.31552, 2.028399, None),
    (-312.8571, 2.0, 1.625882),
    (-214.6567, 0.199994, None),
    (66.4212, 18.109, 1.72),
    (-128.1075, 48.46352, None),  # 25
    (30.0, 6.0, 1.5168),
    (0.0, 1.1, None),
    (0.0, 2.74, 1.471693),
    (0.0, 1.629275, None),  # 29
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
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["f_front"] = focal_length(build(ROWS[0:25]))
print(json.dumps(out))
