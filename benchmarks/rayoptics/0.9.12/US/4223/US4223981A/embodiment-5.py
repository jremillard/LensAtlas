"""Zoom lens, 12 elements, 80 to 196.785 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d21
    1: (6.317, 37.867, 11.205, 45.355874),
    2: (30.317, 22.768, 2.304, 44.541232),
    3: (44.317, 1.103, 9.997, 42.751654),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (104.89, 1.65, 1.7557),  # 1
        (56.03, 6.85, 1.61375),
        (-1109.13, 0.12, None),
        (128.23, 4.0, 1.5168),
        (657.62, d5, None),  # 5
        (123.19, 1.33, 1.72),
        (39.11, 5.38, None),
        (-44.05, 1.24, 1.6),
        (41.86, 3.2, 1.76182),
        (401.44, d10, None),  # 10
        (180.0, 4.5, 1.62041),
        (-51.24, 1.25, 1.62004),
        (-109.709, d13, None),
        (43.0, 5.3, 1.56384),
        (942.715, 1.0, None),  # 15
        (-153.439, 2.0, 1.7495),
        (-587.55, 57.8, None),
        (-24.4, 2.4, 1.713),
        (-40.069, 0.2, None),
        (75.813, 4.0, 1.51823),  # 20
        (-168.69, d21, None),  # 21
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
