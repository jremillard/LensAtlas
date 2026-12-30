"""Zoom lens, 19 elements, 200 to 599.998 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 1.0  # no value depends on it

POSITIONS = {  # d15, d21, d24, d31
    1: (2.561, 74.751, 1.437, 119.876525),
    2: (37.449, 36.901, 4.4, 118.996316),
    3: (48.795, 0.361, 29.593, 117.551297),
}


def rows(d15, d21, d24, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (290.868, 12.0, 1.49782),  # 1
        (-774.673, 0.5, None),
        (135.585, 5.6, 1.75692),
        (92.0, 20.0, 1.49782),
        (455.551, 57.607, None),  # 5
        (-11562.773, 3.5, 1.5168),
        (135.0, 6.0, 1.71736),
        (206.39, 5.0, None),
        (-1945.925, 3.5, 1.60311),
        (155.393, 38.752, None),  # 10
        (220.0, 5.5, 1.5168),
        (-336.868, 0.2, None),
        (190.649, 3.6, 1.80458),
        (138.0, 7.2, 1.5168),
        (-841.391, d15, None),  # 15
        (965.857, 3.5, 1.7552),
        (-115.0, 2.0, 1.67003),
        (63.514, 5.0, None),
        (-66.729, 2.3, 1.744),
        (74.0, 4.0, 1.86074),  # 20
        (1917.11, d21, None),
        (145.0, 7.2, 1.48749),
        (-50.0, 2.4, 1.75692),
        (-91.173, d24, None),
        (63.0, 4.6, 1.49782),  # 25
        (101.589, 52.4, None),
        (117.0, 4.7, 1.60729),
        (-169.393, 14.8, None),
        (-67.051, 1.8, 1.80454),
        (61.641, 5.5, 1.62606),  # 30
        (-104.489, d31, None),  # 31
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
