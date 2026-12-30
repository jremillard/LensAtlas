"""Zoom lens, 18 elements, 35.803 to 102.994 mm, f/3.5 to 4.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d17, d22, d30
    1: (2.0, 29.0, 2.612, 9.399, 55.2),
    2: (15.0, 16.0, 5.446, 5.805, 58.784),
    3: (28.0, 3.0, 8.785, 1.54, 63.059),
}


def rows(d5, d12, d17, d22, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (86.511, 2.0, 1.80518),  # 1
        (51.183, 7.5, 1.62299),
        (427.762, 0.2, None),
        (70.885, 4.5, 1.62299),
        (199.838, d5, None),  # 5
        (233.759, 1.2, 1.7725),
        (23.682, 6.55, None),
        (-87.162, 2.8, 1.80518),
        (-47.532, 1.2, 1.7725),
        (137.152, 0.2, None),  # 10
        (39.984, 3.0, 1.80518),
        (71.425, d12, None),
        (74.685, 3.8, 1.62299),
        (-34.646, 1.0, 1.80515),
        (-52.282, 0.2, None),  # 15
        (30.606, 3.5, 1.62299),
        (100.263, d17, None),
        (117.158, 3.0, 1.71736),
        (-30.468, 1.2, 1.713),
        (57.676, 1.5, None),  # 20
        (-31.452, 1.0, 1.713),
        (101.387, d22, None),
        (-67.226, 5.5, 1.713),
        (-15.451, 1.0, 1.80518),
        (-25.924, 0.2, None),  # 25
        (-236.667, 1.0, 1.8061),
        (28.866, 7.5, 1.62299),
        (-53.562, 0.2, None),
        (44.733, 5.0, 1.62299),
        (98.677, d30, None),  # 30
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["fg1"] = focal_length(build(table[0:5]))
out["fg2"] = focal_length(build(table[5:12]))
out["fg3"] = focal_length(build(table[12:17]))
out["fg5"] = focal_length(build(table[22:30]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
