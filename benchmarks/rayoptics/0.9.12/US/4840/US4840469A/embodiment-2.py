"""Zoom lens, 12 elements, 71.5 to 205 mm, f/4.1 to 5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (1.4, 16.8, 41.267),
    2: (24.501, 10.418, 46.675),
    3: (36.417, 0.946, 69.107),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (120.465, 3.7, 1.5168),  # 1
        (1885.001, 0.1, None),
        (87.589, 2.0, 1.80458),
        (52.453, 7.6, 1.5168),
        (-413.504, d5, None),  # 5
        (-150.683, 1.2, 1.6516),
        (20.543, 3.4, 1.86074),
        (36.361, 4.2, None),
        (-35.217, 1.2, 1.6516),
        (5931.968, d10, None),  # 10
        (106.024, 4.5, 1.50137),
        (-37.807, 0.2, None),
        (65.312, 5.3, 1.5186),
        (-31.533, 1.4, 1.7552),
        (-393.056, 0.8, None),  # 15
        (29.359, 3.6, 1.6935),
        (46.171, 40.2, None),
        (-18.228, 2.1, 1.77279),
        (-29.161, 0.2, None),
        (1024.571, 2.8, 1.69895),  # 20
        (-73.471, d21, None),  # 21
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
