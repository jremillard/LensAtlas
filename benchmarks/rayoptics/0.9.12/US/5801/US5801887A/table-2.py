"""Zoom lens, 9 elements, 46.3 to 72.8 mm, f/4.14 to 5.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d19
    1: (19.70693, 15.458221),
    2: (8.59884, 24.02996),
    3: (1.9983, 32.038603),
}


def rows(d4, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (180.6731, 2.0, 1.748099),  # 1
        (25.7624, 12.4, None),
        (31.9892, 3.5, 1.860741),
        (40.9794, d4, None),
        (92.3941, 4.0, 1.61272),  # 5
        (-48.2802, 0.1, None),
        (34.5105, 5.0, 1.58913),
        (-379.0352, 1.3, None),
        (-42.9964, 2.0, 1.79504),
        (98.184, 1.2, None),  # 10
        (-69.3931, 4.0, 1.5168),
        (-29.0307, 4.0, None),
        (0.0, 15.8, None),
        (-566.3384, 4.3, 1.5168),
        (-65.4513, 18.95, None),  # 15
        (-20.6498, 2.0, 1.796681),
        (-45.7446, 0.1, None),
        (1938.595, 4.8, 1.79631),
        (-118.637, d19, None),  # 19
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
