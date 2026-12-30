"""Zoom lens, 11 elements, 36.01 to 83 mm, f/2.8 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d21
    1: (1.09, 27.284, 46.721288),
    2: (11.36, 15.404, 51.477728),
    3: (15.283, 2.365, 62.583305),
}


def rows(d5, d11, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (12988.0, 1.6, 1.84666),  # 1
        (104.685, 4.49, 1.816),
        (-395.931, 0.16, None),
        (45.751, 5.74, 1.58913),
        (458.05, d5, None),  # 5
        (9802.181, 1.45, 1.883),
        (20.159, 8.43, None),
        (-40.152, 1.18, 1.618),
        (94.619, 0.1, None),
        (45.094, 3.68, 1.80518),  # 10
        (-108.258, d11, None),
        (-1335.144, 2.02, 1.804),
        (-73.057, 0.28, None),
        (43.537, 2.4, 1.804),
        (155.661, 0.1, None),  # 15
        (24.992, 4.31, 1.53172),
        (815.087, 0.97, None),
        (-137.003, 10.44, 1.84666),
        (21.786, 2.86, None),
        (227.782, 3.76, 1.48749),  # 20
        (-25.281, d21, None),  # 21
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
