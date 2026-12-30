"""Zoom lens, 17 elements, 7.22 to 67.9 mm, f/1.2 to 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17  # not given in the patent
EPD = 0.36  # no value depends on it

POSITIONS = {  # d6, d12, d14, d34
    1: (0.8, 51.2, 0.6, 13.87809),
    2: (30.9, 16.1, 5.7, 13.83682),
    3: (47.0, 3.9, 1.8, 13.82513),
}


def rows(d6, d12, d14, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (228.0, 2.0, 1.80518),  # 1
        (57.855, 5.47, None),
        (124.0, 5.9, 1.6968),
        (-265.0, 0.1, None),
        (49.497, 9.47, 1.6968),  # 5
        (-957.523, d6, None),
        (148.0, 1.2, 1.7725),
        (12.8, 5.57, None),
        (-36.2501, 1.0, 1.7725),
        (51.2121, 0.1, None),  # 10
        (27.404, 3.15, 1.84666),
        (2100.0, d12, None),
        (-27.45, 1.2, 1.6968),
        (-161.88, d14, None),
        (0.0, 0.5, 1.51633),  # 15
        (0.0, 4.06, None),
        (412.637, 4.7, 1.7725),
        (-36.621, 0.1, None),
        (69.064, 3.64, 1.6968),
        (-118.6551, 0.1, None),  # 20
        (27.153, 2.921, 1.6968),
        (45.212, 4.62, None),
        (-34.9331, 1.2, 1.84666),
        (-1517.673, 7.03, None),
        (53.551, 5.28, 1.58144),  # 25
        (-73.752, 0.1, None),
        (47.484, 3.47, 1.60311),
        (-112.399, 0.1, None),
        (23.01, 1.2, 1.84666),
        (11.718, 1.22, None),  # 30
        (13.432, 4.22, 1.48749),
        (82.239, 0.61, None),
        (0.0, 4.7, 1.49782),
        (0.0, d34, None),  # 34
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
