"""Endoscope objective, 9 elements, 1.11 to 1.4 mm, f/5.92 to 7.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.055  # no value depends on it

POSITIONS = {  # d11, d14
    1: (0.01, 1.68),
    2: (1.61, 0.08),
}


def rows(d11, d14):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.35, 1.883),  # 1
        (1.144, 0.58, None),
        (0.0, 0.4, 1.521),
        (0.0, 0.15, None),
        (-3.09, 1.9, 1.58144),  # 5
        (-2.598, 0.1, None),
        (12.217, 0.7, 1.58144),
        (-1.073, 0.3, 1.92286),
        (-1.786, 0.1, None),
        (0.0, 0.2, None),  # 10
        (0.0, d11, None),
        (0.0, 0.3, 1.7725),
        (1.398, 0.65, 1.72825),
        (3.845, d14, None),
        (0.0, 0.35, None),  # 15
        (7.303, 1.0, 1.83481),
        (-4.3, 0.05, None),
        (4.95, 1.45, 1.6968),
        (-2.4, 0.3, 1.92286),
        (8.739, 0.33, None),  # 20
        (0.0, 0.4, 1.523),
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, 0.01, 1.513),
        (0.0, 0.65, 1.5051),  # 25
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
