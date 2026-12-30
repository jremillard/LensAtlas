"""Reproduction lens, 6 elements, 88.7 mm, f/7.3 to 7.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6, d7, d9, d11, d13
    1: (1.443, 2.149, 0.233, 0.233, 2.439, 1.007, 258.0847),
    2: (0.233, 2.972, 0.547, 0.547, 2.972, 0.233, 190.4466),
    3: (1.007, 2.439, 0.233, 0.233, 2.149, 1.443, 122.8555),
}


def rows(d2, d4, d6, d7, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-27.158, 1.86, 1.59551),  # 1
        (4184.603, d2, None),
        (77.969, 5.814, 1.65844),
        (-25.635, d4, None),
        (-20.254, 3.142, 1.54814),  # 5
        (-31.628, d6, None),
        (0.0, d7, None),
        (31.628, 3.142, 1.54814),
        (20.254, d9, None),
        (25.635, 5.814, 1.65844),  # 10
        (-77.969, d11, None),
        (-4184.603, 1.86, 1.59551),
        (27.158, d13, None),  # 13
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
