"""Reproduction lens, 11 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-33.8952, 0.2598, 1.49593),  # 1
    (-5.9913, 0.9724, None),
    (1.7523, 0.2485, 1.65306),
    (-12.1051, 0.0027, None),
    (0.923, 0.2224, 1.75176),  # 5
    (1.5059, 0.0741, None),
    (-89.4819, 0.1188, 1.52619),
    (0.4651, 0.2901, None),
    (-0.4534, 0.0927, 1.80878),
    (5.2371, 0.2969, 1.65306),  # 10
    (-0.766, 0.0038, None),
    (3.0174, 0.0741, 1.69992),
    (0.9575, 0.2969, 1.65306),
    (-1.1374, 0.0038, None),
    (1.7454, 0.1558, 1.65306),  # 15
    (0.0, 0.0253, None),
    (0.8624, 0.1853, 1.75376),
    (0.5138, 0.424, 1.65306),
    (1.1629, 0.2768165, None),  # 19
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
