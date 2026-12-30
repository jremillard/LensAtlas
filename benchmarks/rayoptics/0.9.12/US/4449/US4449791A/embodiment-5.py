"""Copying zoom lens, 15 elements, 45.496 to 91.093 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d15, d27
    1: (345.58539, 1.117, 28.201, 57.7992),
    2: (340.1929, 10.236, 19.082, 63.81774),
    3: (332.10638, 18.855, 10.464, 71.3277),
    4: (325.44727, 24.667, 4.652, 77.71311),
}


def rows(d5, d15, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (64.21, 1.7, 1.8052),  # 1
        (39.5, 6.0, 1.6703),
        (171.73, 0.1, None),
        (41.31, 3.3, 1.713),
        (62.29, d5, None),  # 5
        (31.09, 0.9, 1.5512),
        (15.22, 3.2, None),
        (77.26, 0.9, 1.5512),
        (27.29, 2.9, None),
        (-57.16, 2.1, 1.7174),  # 10
        (-27.49, 1.5, None),
        (-23.66, 0.9, 1.6223),
        (371.78, 0.1, None),
        (30.22, 2.1, 1.7174),
        (80.73, d15, None),  # 15
        (38.44, 2.5, 1.6204),
        (-35.07, 1.0, 1.8052),
        (-64.96, 0.1, None),
        (18.76, 1.9, 1.6031),
        (35.56, 4.6, None),  # 20
        (-3930.79, 2.1, 1.788),
        (19.04, 2.4, None),
        (-72.39, 1.0, 1.6127),
        (39.08, 3.8, 1.5182),
        (-26.93, 0.1, None),  # 25
        (32.53, 2.3, 1.5186),
        (298.36, d27, None),  # 27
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
out["fg1"] = focal_length(build(table[0:5]))
out["fg2"] = focal_length(build(table[5:15]))
out["fg3"] = focal_length(build(table[15:27]))
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
print(json.dumps(out))
