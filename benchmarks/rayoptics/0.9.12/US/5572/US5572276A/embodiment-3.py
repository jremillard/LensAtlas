"""Zoom lens, 17 elements, 81.63 to 195 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d15, d20, d32
    1: (2.81, 39.0, 6.5, 43.577708),
    2: (25.04, 21.26, 2.01, 43.581145),
    3: (34.48, 2.5, 11.33, 43.581235),
}


def rows(d8, d15, d20, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (136.121, 4.64, 1.51633),  # 1
        (214.593, 0.2, None),
        (154.153, 3.4, 1.80518),
        (91.146, 16.76, None),
        (101.22, 12.45, 1.43875),  # 5
        (-462.517, 0.1, None),
        (91.133, 10.86, 1.497),
        (-4104.495, d8, None),
        (211.831, 2.0, 1.55963),
        (54.634, 5.93, None),  # 10
        (-152.097, 2.0, 1.7725),
        (37.951, 7.52, 1.80518),
        (-2240.025, 2.89, None),
        (-77.944, 2.0, 1.804),
        (336.807, d15, None),  # 15
        (757.741, 4.31, 1.6968),
        (-94.215, 0.2, None),
        (101.611, 6.28, 1.51633),
        (-87.332, 2.0, 1.80518),
        (-676.414, d20, None),  # 20
        (35.754, 6.43, 1.48749),
        (179.89, 0.1, None),
        (27.141, 6.05, 1.497),
        (67.943, 5.26, None),
        (96.959, 2.06, 1.83481),  # 25
        (22.116, 23.31, None),
        (-233.889, 4.07, 1.54072),
        (-36.129, 5.1, None),
        (-26.444, 1.5, 1.6968),
        (-96.667, 0.1, None),  # 30
        (52.77, 4.16, 1.58913),
        (1921.537, d32, None),  # 32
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
