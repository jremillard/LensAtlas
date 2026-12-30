"""Telephoto lens, 11 elements, 200 mm, f/4.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d12
    1: (1e10, 22.29075, 29.58233),
    2: (499.08, 47.29075, 4.58233),
}


def rows(d6, d12):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (106.12, 8.1, 1.52),  # 1
        (-244.48, 0.5, None),
        (97.64, 8.5, 1.52),
        (-107.23, 0.7, None),
        (-103.74, 2.4, 1.69895),  # 5
        (1192.6899, d6, None),
        (-110.57, 4.0, 1.72825),
        (-55.67, 2.0, 1.5168),
        (210.74, 2.5, None),
        (-211.96, 2.0, 1.72825),  # 10
        (-97.7, 2.0, 1.5168),
        (53.5071, d12, None),
        (-140.6472, 1.5, 1.59507),
        (84.3489, 5.0, 1.61272),
        (-58.5014, 45.2, None),  # 15
        (99.1934, 6.0, 1.62041),
        (57107.6968, 10.0, None),
        (172.1229, 2.5, 1.77279),
        (79.4832, 65.472626, None),  # 19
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
