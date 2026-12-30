"""Zoom lens, 18 elements, 35.883 to 132.932 mm, f/4 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d17, d22, d30
    1: (2.0, 33.149, 2.0, 9.0, 59.917),
    2: (21.875, 15.509, 5.5, 5.5, 67.297),
    3: (36.693, 3.0, 9.0, 2.0, 70.48),
}


def rows(d5, d12, d17, d22, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (79.807, 2.0, 1.80518),  # 1
        (49.15, 10.0, 1.62299),
        (2402.421, 0.2, None),
        (84.472, 5.0, 1.62299),
        (149.339, d5, None),  # 5
        (515.057, 1.2, 1.7725),
        (23.383, 6.55, None),
        (-97.957, 2.8, 1.80518),
        (-48.976, 1.2, 1.7725),
        (111.808, 0.2, None),  # 10
        (40.421, 3.0, 1.80518),
        (81.902, d12, None),
        (77.746, 3.8, 1.62299),
        (-32.635, 1.0, 1.80518),
        (-48.929, 0.2, None),  # 15
        (26.561, 4.0, 1.51633),
        (78.257, d17, None),
        (89.883, 3.0, 1.71736),
        (-27.834, 1.2, 1.713),
        (53.655, 1.5, None),  # 20
        (-32.823, 1.0, 1.7725),
        (82.977, d22, None),
        (-113.128, 5.5, 1.713),
        (-16.331, 1.0, 1.80518),
        (-26.955, 0.2, None),  # 25
        (-564.041, 1.0, 1.8061),
        (26.471, 7.5, 1.62299),
        (-68.614, 0.2, None),
        (41.394, 4.0, 1.62299),
        (73.597, d30, None),  # 30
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
out["fg4"] = focal_length(build(table[17:22]))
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
