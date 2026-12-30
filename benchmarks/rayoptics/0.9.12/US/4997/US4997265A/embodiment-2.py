"""Reproduction lens, 6 elements, 88.7 mm, f/7.4 to 7.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6, d7, d9, d11, d13
    1: (1.42, 4.116, 0.185, 0.358, 4.527, 0.964, 256.622),
    2: (0.233, 5.319, 0.233, 0.233, 5.319, 0.233, 188.9565),
    3: (0.964, 4.527, 0.358, 0.185, 4.116, 1.42, 121.3483),
}


def rows(d2, d4, d6, d7, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-27.307, 1.863, 1.5927),  # 1
        (632.415, d2, None),
        (64.66, 5.822, 1.67003),
        (-29.266, d4, None),
        (-19.954, 2.143, 1.53172),  # 5
        (-28.533, d6, None),
        (0.0, d7, None),
        (28.533, 2.143, 1.53172),
        (19.954, d9, None),
        (29.266, 5.822, 1.67003),  # 10
        (-64.66, d11, None),
        (-632.415, 1.863, 1.5927),
        (27.307, d13, None),  # 13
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
