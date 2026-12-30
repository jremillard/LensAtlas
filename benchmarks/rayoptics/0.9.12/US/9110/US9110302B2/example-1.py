"""Endoscope objective, 9 elements, 1.14 to 1.4 mm, f/6.15 to 7.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.057  # no value depends on it

POSITIONS = {  # d11, d16
    1: (0.28, 1.64),
    2: (1.68, 0.24),
}


def rows(d11, d16):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.35, 1.883),  # 1
        (1.132, 0.8, None),
        (0.0, 0.4, 1.521),
        (0.0, 0.25, None),
        (-3.398, 1.7, 1.58144),  # 5
        (-2.28, 0.3, None),
        (6.543, 0.8, 1.51742),
        (-1.322, 0.3, 1.92286),
        (-2.049, 0.05, None),
        (0.0, 0.03, None),  # 10
        (0.0, d11, None),
        (0.0, 0.03, None),
        (0.0, 0.3, 1.7725),
        (1.354, 0.55, 1.72825),
        (3.521, 0.18, None),  # 15
        (0.0, d16, None),
        (4.48, 1.15, 1.816),
        (-5.772, 0.05, None),
        (4.703, 1.53, 1.618),
        (-2.32, 0.35, 1.92286),  # 20
        (10.721, 0.15, None),
        (0.0, 0.4, 1.523),
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, 0.01, 1.513),  # 25
        (0.0, 0.65, 1.5051),  # 26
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
