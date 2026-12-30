"""Zoom lens, 11 elements, 9.75 to 28 mm, f/0.97 to 1.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.49  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (28.08, 1.601, 0.08775735),
    2: (13.592, 9.731, 0.08782323),
    3: (1.1, 29.863, 0.0877602),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (66.826, 1.2, 1.7725),  # 1
        (38.947, 2.1, None),
        (-64.082, 1.2, 1.7725),
        (21.517, 2.8, 1.84666),
        (66.539, d5, None),  # 5
        (154.797, 1.1, 1.84666),
        (21.951, 4.9, 1.7725),
        (-61.27, 0.1, None),
        (38.003, 3.1, 1.7725),
        (-135.612, d10, None),  # 10
        (0.0, 1.5, None),
        (11.467, 5.0, 1.7725),
        (15.14, 2.8, None),
        (-139.975, 1.6, 1.7569),
        (8.925, 2.3, None),  # 15
        (-46.329, 1.9, 1.7725),
        (-16.484, 0.1, None),
        (15.006, 2.7, 1.7725),
        (-42.687, 1.0, None),
        (0.0, 8.5, 1.45851),  # 20
        (0.0, d21, None),  # 21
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
