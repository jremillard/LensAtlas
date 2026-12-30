"""Zoom projection lens for a liquid crystal projector, 10 elements, focal length 0.997 to 1.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d10, d18, d24
    1: (0.296, 0.323, 0.073, -1.19771e-05),
    2: (0.158, 0.332, 0.358, -0.001807478),
    3: (0.04, 0.337, 0.699, -0.01061991),
}


def rows(d8, d10, d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (1.07, 0.058, 1.80518),  # 1
        (0.593, 0.058, None),
        (1.931, 0.058, 1.68893),
        (0.587, 0.304, None),
        (-1.602, 0.058, 1.51823),  # 5
        (0.76, 0.0, None),
        (0.76, 0.097, 1.84666),
        (0.0, d8, None),
        (2.012, 0.075, 1.70154),
        (-1.566, d10, None),  # 10
        (-0.678, 0.044, 1.69895),
        (-1.584, 0.262, None),
        (-2.213, 0.047, 1.80518),
        (1.567, 0.0, None),
        (1.567, 0.115, 1.5168),  # 15
        (-0.772, 0.003, None),
        (4.436, 0.076, 1.65844),
        (-1.549, d18, None),
        (0.0, 0.58, 1.51633),
        (0.0, 1.832, None),  # 20
        (1.016, 0.098, 1.5168),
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
