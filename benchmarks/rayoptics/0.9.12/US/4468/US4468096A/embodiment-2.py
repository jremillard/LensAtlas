"""Zoom lens, 13 elements, 80 to 195.201 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d14, d22
    1: (3.183, 30.583, 16.385, 42.743888),
    2: (33.774, 13.759, 2.617, 42.744218),
    3: (43.299, 0.977, 5.874, 42.745081),
}


def rows(d5, d11, d14, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (107.5, 1.7, 1.80518),  # 1
        (59.0, 8.1, 1.63854),
        (-1028.518, 0.1216, None),
        (145.0, 4.0, 1.5168),
        (943.041, d5, None),  # 5
        (-300.0, 1.0, 1.80218),
        (59.0, 6.1, 1.75692),
        (-40.0, 0.9, 1.58913),
        (55.214, 4.1, None),
        (-43.3, 1.1, 1.58913),  # 10
        (261.765, d11, None),
        (169.0, 5.5, 1.60311),
        (-31.4, 0.9, 1.7552),
        (-63.009, d14, None),
        (33.3, 5.3, 1.51009),  # 15
        (439.08, 3.0, None),
        (-142.5, 2.0, 1.79504),
        (-564.561, 46.5, None),
        (-20.3, 2.4, 1.713),
        (-31.167, 0.2, None),  # 20
        (57.0, 5.3, 1.54072),
        (349.164, d22, None),  # 22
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
