"""Zoom lens, 18 elements, 35.935 to 102.961 mm, f/3.5 to 4.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d17, d22, d30
    1: (2.0, 30.0, 3.076, 8.188, 55.233),
    2: (17.0, 15.0, 4.768, 4.824, 61.92),
    3: (29.0, 3.0, 6.827, 1.899, 67.294),
}


def rows(d5, d12, d17, d22, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (185.306, 2.0, 1.80518),  # 1
        (73.849, 6.8, 1.62299),
        (-396.945, 0.2, None),
        (61.247, 5.3, 1.62299),
        (171.424, d5, None),  # 5
        (471.412, 1.2, 1.713),
        (23.316, 6.55, None),
        (-75.269, 2.8, 1.80518),
        (-41.887, 1.2, 1.7725),
        (146.612, 0.2, None),  # 10
        (42.007, 3.0, 1.80518),
        (81.91, d12, None),
        (94.887, 3.8, 1.62299),
        (-35.874, 1.0, 1.80518),
        (-53.215, 0.2, None),  # 15
        (29.167, 3.5, 1.62299),
        (142.742, d17, None),
        (230.823, 3.0, 1.71736),
        (-32.895, 1.2, 1.713),
        (64.352, 1.5, None),  # 20
        (-33.608, 1.0, 1.713),
        (119.484, d22, None),
        (-63.017, 5.5, 1.713),
        (-16.412, 1.0, 1.80518),
        (-26.401, 0.2, None),  # 25
        (-170.315, 1.0, 1.8061),
        (26.537, 7.5, 1.62299),
        (-54.322, 0.2, None),
        (48.635, 7.0, 1.62299),
        (159.14, d30, None),  # 30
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
