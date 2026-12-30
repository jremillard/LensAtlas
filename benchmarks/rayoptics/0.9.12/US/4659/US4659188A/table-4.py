"""Zoom lens, 13 elements, 35.9 to 101.42 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d16, d26
    1: (0.5, 10.79, 10.77, 48.46),
    2: (9.65, 7.07, 5.34, 53.89),
    3: (17.79, 2.84, 1.43, 57.8),
    4: (20.76, 0.6, 0.7, 58.53),
}


def rows(d6, d13, d16, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (97.471, 2.0, 1.805),  # 1
        (46.414, 0.961, None),
        (44.857, 7.5, 1.517),
        (-204.325, 0.1, None),
        (33.332, 5.0, 1.658),  # 5
        (67.053, d6, None),
        (48.154, 1.4, 1.834),
        (16.552, 9.047, None),
        (-29.301, 1.2, 1.773),
        (37.735, 0.2, None),  # 10
        (30.244, 5.8, 1.673),
        (-13.65, 1.2, 1.773),
        (-101.59, d13, None),
        (0.0, 1.04, None),
        (651.451, 2.5, 1.834),  # 15
        (-75.022, d16, None),
        (148.051, 2.664, 1.834),
        (-59.655, 0.1, None),
        (17.272, 3.6, 1.517),
        (80.238, 0.57, None),  # 20
        (-2295.605, 6.06, 1.785),
        (17.7, 6.307, None),
        (47.296, 2.0, 1.805),
        (28.126, 0.931, None),
        (29.714, 6.0, 1.517),  # 25
        (-40.167, d26, None),  # 26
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
