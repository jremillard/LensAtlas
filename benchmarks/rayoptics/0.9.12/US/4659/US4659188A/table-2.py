"""Zoom lens, 14 elements, 28.83 to 131 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d17, d26
    1: (1.0, 19.33, 16.61, 56.93),
    2: (14.92, 11.77, 10.25, 68.19),
    3: (26.31, 6.24, 4.38, 78.01),
    4: (34.52, 1.51, 0.91, 83.26),
}


def rows(d5, d12, d17, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (160.69, 2.5, 1.805),  # 1
        (56.19, 10.27, 1.517),
        (-144.312, 0.2, None),
        (40.25, 4.1, 1.806),
        (69.987, d5, None),  # 5
        (61.0, 1.5, 1.806),
        (15.18, 5.18, None),
        (-40.0, 1.4, 1.773),
        (49.5, 0.2, None),
        (28.0, 7.2, 1.673),  # 10
        (-15.415, 1.2, 1.773),
        (-619.0, d12, None),
        (0.0, 1.5, None),
        (63.588, 3.53, 1.697),
        (-42.087, 0.48, None),  # 15
        (-30.682, 1.65, 1.806),
        (-64.5, d17, None),
        (34.42, 4.63, 1.581),
        (-156.8, 0.2, None),
        (114.94, 9.39, 1.517),  # 20
        (-31.69, 1.22, 1.805),
        (34.42, 2.48, None),
        (-88.0, 2.4, 1.806),
        (-38.9, 0.2, None),
        (104.5, 2.86, 1.806),  # 25
        (-140.0, d26, None),  # 26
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
