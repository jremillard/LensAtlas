"""Zoom lens, 15 elements, 60.4 to 209.7 mm, f/3.5 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d16, d26
    1: (1.23, 25.8, 1.42, 34.217507),
    2: (24.85, 14.78, 0.62, 46.035167),
    3: (43.42, 0.2, 7.61, 53.583004),
}


def rows(d5, d11, d16, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (153.568, 1.47, 1.80368),  # 1
        (57.615, 7.33, 1.5168),
        (-1413.023, 0.17, None),
        (72.986, 6.39, 1.5168),
        (-280.307, d5, None),  # 5
        (-399.928, 1.99, 1.59507),
        (-71.893, 0.78, 1.80411),
        (42.14, 4.66, None),
        (-32.681, 0.78, 1.58913),
        (53.953, 3.62, 1.86074),  # 10
        (-372.244, d11, None),
        (132.871, 3.37, 1.67025),
        (-121.027, 0.86, None),
        (87.297, 5.78, 1.5186),
        (-42.627, 0.78, 1.80368),  # 15
        (-238.453, d16, None),
        (49.071, 4.06, 1.6968),
        (-455.672, 3.37, None),
        (-355.293, 3.02, 1.5186),
        (-64.065, 1.21, None),  # 20
        (-63.266, 1.38, 1.7847),
        (-287.768, 39.86, None),
        (-19.694, 1.99, 1.713),
        (-38.656, 0.09, None),
        (154.955, 2.42, 1.64831),  # 25
        (-110.666, d26, None),  # 26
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
