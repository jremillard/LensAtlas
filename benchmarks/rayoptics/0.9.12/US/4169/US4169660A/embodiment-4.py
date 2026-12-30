"""Zoom lens, 10 elements, 100 to 190.975 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d19
    1: (91.2871, 120.820928),
    2: (39.2561, 146.670061),
    3: (0.235, 183.714184),
}


def rows(d9, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (194.236, 19.4, 1.60311),  # 1
        (-2352.847, 3.3, None),
        (1956.251, 4.2, 1.6935),
        (67.296, 18.9, None),
        (578.411, 8.3, 1.71736),  # 5
        (-1049.234, 4.2, 1.72),
        (154.167, 17.0, None),
        (99.498, 10.8, 1.61293),
        (197.219, d9, None),
        (169.87, 12.5, 1.52),  # 10
        (-427.556, 0.3, None),
        (79.709, 12.5, 1.52),
        (337.201, 0.3, None),
        (55.199, 12.5, 1.52),
        (89.146, 10.8, None),  # 15
        (457.998, 4.2, 1.80518),
        (47.719, 14.4, None),
        (161.673, 10.5, 1.64831),
        (-151.051, d19, None),  # 19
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
