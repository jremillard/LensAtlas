"""Camera lens with converter that steadies the picture, 15 elements, 382.2 mm, f/3.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d24, d32
    1: (1e10, 23.627, 54.276),
    2: (16178.8, 38.494, 39.402),
}


def rows(d24, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (0.0, 4.0, 1.5168),  # 1
        (0.0, 0.6, None),
        (117.215, 14.4, 1.49782),
        (9900.139, 0.3, None),
        (121.682, 16.8, 1.49782),  # 5
        (-409.936, 4.1, None),
        (-335.168, 4.7, 1.7495),
        (478.702, 34.72, None),
        (105.785, 3.5, 1.6968),
        (35.547, 14.4, 1.59319),  # 10
        (180.465, 5.042, None),
        (-13034.117, 6.6, 1.80384),
        (-80.574, 2.3, 1.58913),
        (119.999, 5.1, None),
        (-174.189, 2.3, 1.67025),  # 15
        (65.069, 15.956, None),
        (147.298, 7.6, 1.49782),
        (-71.751, 2.5, None),
        (-54.416, 2.3, 1.80458),
        (-175.616, 9.4, None),  # 20
        (-269.771, 5.4, 1.74),
        (-66.843, 33.6, None),
        (0.0, 2.0, 1.5168),
        (0.0, d24, None),
        (262.037, 4.0, 1.54814),  # 25
        (-86.751, 0.2, None),
        (-322.74, 1.8, 1.84042),
        (42.5, 0.3, None),
        (39.8, 6.5, 1.59507),
        (-163.763, 3.0, None),  # 30
        (-58.281, 2.0, 1.84042),
        (-235.166, d32, None),  # 32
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["f_converter"] = focal_length(build(table[24:32]))
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
