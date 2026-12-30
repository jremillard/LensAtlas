"""Zoom lens, 10 elements, 36.04 to 78.004 mm, f/3.6 to 7.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d19
    1: (10.2852, 10.113019),
    2: (4.8152, 28.035112),
    3: (1.4252, 52.108564),
}


def rows(d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (20.99, 2.95, 1.552),  # 1
        (41.899, 1.4, None),
        (-25.049, 1.5, 1.80411),
        (163.217, 1.2, None),
        (-15.937, 2.0, 1.62606),  # 5
        (-21.151, 0.2, None),
        (117.271, 3.0, 1.80384),
        (-40.288, 0.2, None),
        (38.442, 4.0, 1.51823),
        (-10.289, 1.0, 1.86074),  # 10
        (-17.19, 2.56, None),
        (-87.498, 1.2, 1.7552),
        (-44.78, d13, None),
        (-39.678, 2.7, 1.79504),
        (-14.835, 1.66, None),  # 15
        (-12.767, 1.4, 1.878),
        (-46.252, 1.9, None),
        (-17.23, 1.3, 1.80411),
        (-44.431, d19, None),  # 19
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
out["bf_3"] = focus(lens)
print(json.dumps(out))
