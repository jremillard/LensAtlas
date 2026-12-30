"""Zoom lens, 12 elements, 80 to 196.785 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d21
    1: (5.313, 38.296, 11.078, 45.85595),
    2: (29.313, 23.197, 2.177, 45.856014),
    3: (43.313, 1.532, 9.87, 45.856206),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (169.3, 4.0, 1.5168),  # 1
        (-594.27, 0.12, None),
        (92.56, 1.65, 1.7557),
        (51.26, 6.85, 1.61375),
        (591.773, d5, None),  # 5
        (124.16, 1.33, 1.72),
        (39.93, 5.07, None),
        (-45.1, 1.24, 1.6),
        (41.07, 3.2, 1.76182),
        (290.359, d10, None),  # 10
        (164.56, 4.5, 1.62041),
        (-26.0, 1.25, 1.62004),
        (-116.319, d13, None),
        (43.0, 5.3, 1.56384),
        (942.715, 1.0, None),  # 15
        (-153.439, 2.0, 1.7495),
        (-587.55, 57.8, None),
        (-24.1, 2.4, 1.713),
        (-40.069, 0.2, None),
        (75.813, 4.0, 1.51823),  # 20
        (-151.0, d21, None),  # 21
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
