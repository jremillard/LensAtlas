"""Zoom lens, 13 elements, 71.4 to 147 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d23
    1: (2.635, 25.177, 8.785, 56.36667),
    2: (18.849, 15.535, 2.213, 56.36722),
    3: (30.149, 1.701, 4.747, 56.36707),
}


def rows(d5, d10, d13, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (139.073, 6.3, 1.61272),  # 1
        (-76.188, 2.2, 1.6727),
        (521.12, 0.1, None),
        (85.191, 4.0, 1.58913),
        (-647.477, d5, None),  # 5
        (-1347.387, 3.8, 1.78472),
        (-41.465, 1.5, 1.6968),
        (57.285, 2.88, None),
        (-50.391, 1.5, 1.6968),
        (176.105, d10, None),  # 10
        (51.821, 1.5, 1.6727),
        (24.94, 5.2, 1.51823),
        (-101.94, d13, None),
        (48.054, 3.8, 1.51633),
        (156.159, 0.1, None),  # 15
        (19.664, 4.3, 1.51633),
        (31.396, 6.47, None),
        (154.692, 3.56, 1.7552),
        (21.92, 4.88, None),
        (31.084, 4.84, 1.60717),  # 20
        (-27.453, 3.08, None),
        (-19.659, 1.5, 1.63854),
        (-121.73, d23, None),  # 23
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_g1"] = focal_length(build(table[0:5]))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
