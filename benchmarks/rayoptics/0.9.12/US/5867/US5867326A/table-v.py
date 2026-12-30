"""Zoom projection lens for a liquid crystal projector, 10 elements, focal length 0.996 to 1.37. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d10, d18, d24
    1: (0.376, 0.42, 0.073, -8.8738e-06),
    2: (0.196, 0.438, 0.372, -0.001984793),
    3: (0.042, 0.447, 0.722, -0.004503454),
}


def rows(d8, d10, d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (1.873, 0.058, 1.80518),  # 1
        (0.771, 0.092, None),
        (-1.9, 0.051, 1.6727),
        (0.867, 0.252, None),
        (-17.564, 0.065, 1.51823),  # 5
        (1.003, 0.0, None),
        (1.003, 0.119, 1.84666),
        (-6.336, d8, None),
        (2.623, 0.09, 1.70154),
        (-1.918, d10, None),  # 10
        (-0.805, 0.049, 1.80518),
        (-1.189, 0.375, None),
        (-2.665, 0.052, 1.80518),
        (1.701, 0.0, None),
        (1.701, 0.142, 1.51633),  # 15
        (-0.958, 0.003, None),
        (3.967, 0.072, 1.65844),
        (-2.287, d18, None),
        (0.0, 0.727, 1.51633),
        (0.0, 1.835, None),  # 20
        (1.018, 0.098, 1.5168),
        (0.0, 0.084, None),
        (0.0, 0.017, 1.51633),
        (0.0, d24, None),  # 24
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
out["f_group1"] = focal_length(build(table[0:8]))
out["f_group2"] = focal_length(build(table[8:10]))
out["f_group3"] = focal_length(build(table[10:18]))
out["f_group4"] = focal_length(build(table[20:22]))
print(json.dumps(out))
