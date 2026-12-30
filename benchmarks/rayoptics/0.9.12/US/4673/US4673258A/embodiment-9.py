"""Zoom lens, 10 elements, 102 to 195 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d16, d20
    1: (3.0, 19.5, 34.929, 36.472498),
    2: (25.471, 9.7, 16.59, 64.611225),
    3: (46.424, 3.5, 1.0, 86.401449),
}


def rows(d6, d10, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (71.084, 2.0, 1.84666),  # 1
        (50.748, 1.0, None),
        (48.988, 5.0, 1.618),
        (390.051, 0.2, None),
        (54.975, 2.5, 1.618),  # 5
        (66.122, d6, None),
        (-56.735, 1.5, 1.60311),
        (77.784, 0.641, None),
        (67.223, 2.0, 1.80518),
        (149.121, d10, None),  # 10
        (-494.447, 2.2, 1.6228),
        (-74.738, 0.15, None),
        (144.947, 4.0, 1.6228),
        (-31.543, 0.5, None),
        (-30.539, 1.1, 1.80518),  # 15
        (-62.413, d16, None),
        (-280.962, 3.104, 1.7569),
        (-33.877, 0.654, None),
        (-31.193, 1.8, 1.7725),
        (82.513, d20, None),  # 20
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
