"""Endoscope objective, 6 elements, 2.27 to 2.39 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.11  # no value depends on it

POSITIONS = {  # d5, d8, d11
    1: (0.827, 1.296, 2.594),
    2: (0.318, 0.392, 4.006),
}


def rows(d5, d8, d11):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.386, 1.883),  # 1
        (2.641, 0.868, 1.92286),
        (7.63, 0.157, None),
        (-55.408, 0.29, 1.84666),
        (9.391, d5, None),  # 5
        (0.0, 0.058, None),
        (-1.799, 1.303, 1.7725),
        (-1.563, d8, None),
        (22.265, 0.482, 1.92286),
        (4.783, 1.321, 1.7725),  # 10
        (-3.791, d11, None),
        (0.0, 1.5, 1.51633),
        (0.0, 0.05, None),  # 13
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
