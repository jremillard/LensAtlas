"""Zoom lens, 10 elements, 39 to 62 mm, f/3.5 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d8, d16, d18
    1: (2.0, 5.032, 12.99, 10.009319),
    2: (13.497, 2.139, 3.028, 22.86291),
}


def rows(d5, d8, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (72.478, 1.5, 1.84666),  # 1
        (33.038, 3.3, 1.6968),
        (105.233, 0.15, None),
        (20.139, 3.7, 1.6968),
        (42.916, d5, None),  # 5
        (-39.345, 1.1, 1.7425),
        (21.444, 1.7, 1.84666),
        (43.595, d8, None),
        (47.768, 1.777, 1.7725),
        (-48.305, 0.15, None),  # 10
        (20.195, 1.75, 1.72),
        (132.66, 0.28, None),
        (-75.7, 1.222, 1.80518),
        (23.071, 2.913, None),
        (54.355, 2.785, 1.66446),  # 15
        (-32.663, d16, None),
        (-17.493, 1.8, 1.7725),
        (-62.281, d18, None),  # 18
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
