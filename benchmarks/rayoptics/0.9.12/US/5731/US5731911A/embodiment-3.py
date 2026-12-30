"""Reproduction lens, 8 elements, 143 to 134.1 mm, f/10.9 to 10.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d14, d16
    1: (2.0, 6.56, 40.0, 4.784116),
    2: (7.28, 6.39, 34.89, 4.861392),
}


def rows(d4, d7, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (18.97, 3.51, 1.6129),  # 1
        (-138.69, 1.85, 1.85),
        (20.99, 1.4, None),
        (0.0, d4, None),
        (19.53, 5.78, 1.4875),  # 5
        (-31.27, 2.1, 1.8467),
        (-57.19, d7, None),
        (31.62, 5.99, 1.5927),
        (-16.13, 3.4, 1.85),
        (42.62, 22.97, None),  # 10
        (-15.11, 2.5, 1.6968),
        (-62.57, 7.54, None),
        (126.35, 6.99, 1.7006),
        (-98.37, d14, None),
        (0.0, 3.0, 1.5168),  # 15
        (0.0, d16, None),  # 16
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
