"""Zoom lens, 12 elements, 80 to 200 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d21
    1: (3.229, 32.195, 19.006, 42.411727),
    2: (28.213, 20.247, 5.97, 42.339518),
    3: (44.014, 1.355, 9.06, 42.172969),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (131.893, 4.5, 1.56384),  # 1
        (-428.12, 0.1, None),
        (166.732, 7.3, 1.60311),
        (-128.331, 2.0, 1.80518),
        (-1348.93, d5, None),  # 5
        (-280.0, 3.4, 1.7552),
        (-39.0, 0.9, 1.5168),
        (52.182, 4.1, None),
        (-39.47, 1.1, 1.58913),
        (126.118, d10, None),  # 10
        (171.444, 4.15, 1.62041),
        (-33.125, 0.9, 1.7552),
        (-67.765, d13, None),
        (38.04, 5.3, 1.5168),
        (795.392, 1.0, None),  # 15
        (-151.741, 2.0, 1.75692),
        (-582.0, 55.8, None),
        (-23.129, 2.4, 1.713),
        (-39.626, 0.2, None),
        (68.585, 5.3, 1.51823),  # 20
        (-138.19, d21, None),  # 21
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
