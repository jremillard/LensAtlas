"""Zoom lens, 13 elements, 51.6 to 195.09 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d15, d22
    1: (1.541, 42.732, 3.0, 47.77742),
    2: (21.541, 25.023, 20.709, 47.777259),
    3: (37.32, 5.681, 40.055, 47.773678),
}


def rows(d5, d10, d15, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (133.0513, 2.8, 1.80518),  # 1
        (59.5519, 6.3, 1.43387),
        (926.53642, 0.1, None),
        (63.89169, 5.6, 1.60562),
        (-1078.87057, d5, None),  # 5
        (607.48246, 4.0, 1.84666),
        (-45.99987, 1.5, 1.6968),
        (51.2521, 3.983, None),
        (-42.48356, 1.5, 1.7725),
        (172.62281, d10, None),  # 10
        (102.34454, 1.5, 1.84666),
        (43.29393, 6.0, 1.618),
        (-108.15183, 0.1, None),
        (197.30914, 4.0, 1.7725),
        (-97.89799, d15, None),  # 15
        (23.46285, 6.5, 1.6228),
        (-53.25571, 2.5, 1.7725),
        (23.871, 20.132, None),
        (-173.49776, 4.5, 1.61375),
        (-26.03247, 4.345, None),  # 20
        (-22.97578, 4.18, 1.7725),
        (-47.50335, d22, None),  # 22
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
