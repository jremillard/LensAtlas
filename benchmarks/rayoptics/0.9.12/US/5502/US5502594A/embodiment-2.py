"""Zoom lens, 10 elements, 82 to 196 mm, f/4.62 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d9, d14, d17
    1: (2.8064, 2.981, 24.5298, 23.3891, 40.60113),
    2: (24.7099, 0.5461, 14.9373, 13.513, 62.50322),
    3: (39.955, 7.4257, 2.7893, 3.5363, 77.74795),
}


def rows(d4, d7, d9, d14, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (53.993, 2.2, 1.80458),  # 1
        (37.137, 0.5, None),
        (37.749, 7.0, 1.5168),
        (-228.729, d4, None),
        (-42.349, 1.5, 1.66755),  # 5
        (32.372, 3.0, 1.7552),
        (-105.299, d7, None),
        (-300.511, 2.0, 1.78797),
        (68.734, d9, None),
        (474.746, 3.0, 1.58267),  # 10
        (-35.274, 0.5, None),
        (45.251, 4.5, 1.56384),
        (-32.297, 1.7, 1.80458),
        (-242.346, d14, None),
        (0.0, 4.0, 1.7847),  # 15
        (-24.282, 1.5, 1.67163),
        (28.801, d17, None),  # 17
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
