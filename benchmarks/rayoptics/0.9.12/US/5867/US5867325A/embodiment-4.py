"""Zoom lens, 11 elements, 28.87 to 80.84 mm, f/3.6 to 7.34. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15, d21
    1: (13.42, 9.181, 9.333458),
    2: (6.6257, 6.6263, 20.981278),
    3: (1.2832, 3.8495, 47.243107),
}


def rows(d4, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (-82.7365, 1.412, 1.77279),  # 1
        (18.1947, 3.85, None),
        (21.8527, 3.08, 1.7552),
        (71.7324, d4, None),
        (31.5772, 3.85, 1.5168),  # 5
        (-21.3396, 1.283, 1.80458),
        (-32.8561, 2.566, None),
        (13.1157, 2.823, 1.5168),
        (34.9292, 1.283, None),
        (-49.1259, 1.283, 1.84042),  # 10
        (11.6852, 3.465, 1.5186),
        (-104.8487, 0.257, None),
        (30.9481, 2.951, 1.5168),
        (-30.3113, 0.642, None),
        (0.0, d15, None),  # 15
        (-52.5153, 3.208, 1.72825),
        (-16.4585, 1.283, None),
        (-14.7819, 1.283, 1.79668),
        (-29.1527, 3.336, None),
        (-12.3545, 1.54, 1.77279),  # 20
        (-55.9648, d21, None),  # 21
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
