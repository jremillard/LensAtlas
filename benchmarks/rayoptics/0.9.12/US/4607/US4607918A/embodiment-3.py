"""Zoom lens, 9 elements, 36 to 67.9 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d18
    1: (51.43, 38.66449),
    2: (1.51, 58.63941),
}


def rows(d6, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (78.69, 2.37, 1.78472),  # 1
        (28.373, 11.3, None),
        (-87.953, 1.71, 1.757),
        (108.05, 1.69, None),
        (59.711, 6.4, 1.7847),  # 5
        (-162.087, d6, None),
        (158.847, 3.7, 1.51633),
        (-117.834, 0.1, None),
        (25.974, 6.82, 1.51633),
        (97.653, 0.1, None),  # 10
        (41.687, 4.5, 1.54072),
        (147.91, 6.61, None),
        (-59.973, 5.62, 1.7847),
        (25.362, 2.88, None),
        (64.385, 7.48, 1.7725),  # 15
        (-25.689, 2.21, None),
        (-21.628, 1.5, 1.71301),
        (-43.593, d18, None),  # 18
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
out["f_g1"] = focal_length(build(table[0:6]))
out["f_g2"] = focal_length(build(table[6:18]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
