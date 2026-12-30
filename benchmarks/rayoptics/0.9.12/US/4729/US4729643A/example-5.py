"""Zoom lens, 12 elements, 72.1 to 205.91 mm, f/4.12 to 5.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d20
    1: (3.085, 24.056, 40.293),
    2: (22.263, 15.436, 43.48),
    3: (32.749, 2.385, 59.789),
}


def rows(d3, d8, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (49.855, 1.4, 1.80518),  # 1
        (35.065, 6.6, 1.5168),
        (-249.785, d3, None),
        (-72.8, 1.0, 1.6968),
        (20.983, 3.5, 1.80518),  # 5
        (53.274, 2.6, None),
        (-57.838, 1.0, 1.60311),
        (238.46, d8, None),
        (230.948, 4.1, 1.48749),
        (-36.522, 0.3, None),  # 10
        (34.907, 2.8, 1.48749),
        (82.936, 0.3, None),
        (36.394, 5.0, 1.48749),
        (-47.014, 1.0, 1.80518),
        (230.855, 25.0, None),  # 15
        (-198.632, 1.0, 1.744),
        (23.666, 4.0, 1.5927),
        (-25.587, 5.8, None),
        (-19.438, 1.0, 1.6968),
        (-88.124, d20, None),  # 20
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
