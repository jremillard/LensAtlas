"""Converter lens, 14 elements, 352.8 mm, f/3.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.6  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d24, d29
    1: (1e10, 23.588, 52.29),
    2: (25798.4, 35.992, 39.886),
}


def rows(d24, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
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
        (11292.241, 6.7, 1.61293),  # 25
        (-40.0, 1.8, 1.84042),
        (-60.918, 4.0, None),
        (-73.775, 2.0, 1.84042),
        (563.228, d29, None),  # 29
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
