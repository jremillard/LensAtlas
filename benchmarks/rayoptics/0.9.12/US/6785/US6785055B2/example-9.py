"""Zoom lens, 16 elements, 20.1 to 23.5 mm, f/2.97 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d13, d15, d22, d28, d36
    1: (8.0, 5.0, 17.0, 21.0, 8.6, 0.526),
    2: (8.139, 14.897, 9.964, 25.0, 4.6, 0.526),
    3: (8.747, 24.759, 2.494, 29.0, 0.6, 0.526),
}


def rows(d10, d13, d15, d22, d28, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (93.585, 3.8, 1.62041),  # 1
        (44.703, 8.0, None),
        (98.975, 3.5, 1.713),
        (46.71, 9.7, None),
        (-1527.207, 6.5, 1.744),  # 5
        (-71.833, 0.2, None),
        (100.293, 2.7, 1.618),
        (35.625, 15.5, None),
        (-30.347, 2.5, 1.618),
        (-39.987, d10, None),  # 10
        (-49.434, 1.8, 1.71736),
        (306.872, 10.0, 1.7725),
        (-41.284, d13, None),
        (84.145, 5.2, 1.805),
        (5043.373, d15, None),  # 15
        (2627.707, 1.4, 1.618),
        (29.115, 3.3, None),
        (54.653, 2.8, 1.7552),
        (213.662, 5.5, None),
        (-40.728, 2.5, 1.62004),  # 20
        (-34.056, 14.8, None),
        (0.0, d22, None),
        (-269.004, 6.7, 1.4931),
        (-32.073, 1.2, None),
        (-36.756, 1.9, 1.8061),  # 25
        (160.778, 3.0, None),
        (-190.364, 7.0, 1.4931),
        (-37.692, d28, None),
        (193.765, 6.0, 1.4931),
        (-72.488, 0.2, None),  # 30
        (55.839, 6.4, 1.4931),
        (-645.299, 25.8, None),
        (0.0, 32.5, 1.5168),
        (0.0, 4.0, None),
        (0.0, 3.0, 1.50847),  # 35
        (0.0, d36, None),  # 36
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
