"""Zoom lens, 13 elements, 14 to 42 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.7  # no value depends on it

POSITIONS = {  # d5, d10, d12, d25
    1: (0.6, 17.4871, 1.2558, 23.305135),
    2: (9.404, 8.204, 1.725, 23.314069),
    3: (16.075, 2.434, 0.855, 23.286821),
}


def rows(d5, d10, d12, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (145.4589, 1.16, 1.80518),  # 1
        (28.8038, 7.3, 1.62012),
        (-124.4191, 0.17, None),
        (28.038, 5.6, 1.62045),
        (194.2344, d5, None),  # 5
        (27.2667, 1.04, 1.7859),
        (10.3892, 3.95, None),
        (-15.8056, 1.04, 1.70154),
        (13.5487, 3.4, 1.84666),
        (-92.7796, d10, None),  # 10
        (-11.9646, 1.0, 1.713),
        (-42.5665, d12, None),
        (-85.6664, 2.7002, 1.5927),
        (-17.9449, 0.8553, None),
        (0.0, 2.0, None),  # 15
        (21.1736, 4.5115, 1.6223),
        (-27.2639, 0.21, None),
        (14.3135, 3.16, 1.51742),
        (115.782, 1.2, None),
        (-25.5498, 1.6617, 1.84666),  # 20
        (15.215, 8.5579, None),
        (2332.0237, 4.2478, 1.51112),
        (-20.8501, 0.1342, None),
        (33.859, 4.6445, 1.48749),
        (-61.6882, d25, None),  # 25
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
