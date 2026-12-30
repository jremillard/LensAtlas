"""Zoom lens, 13 elements, 135 to 405 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d12, d15, d23
    1: (7.8, 60.78, 33.903, 84.560989),
    2: (58.166, 30.75, 13.567, 84.557054),
    3: (74.955, 0.72, 26.808, 84.549829),
}


def rows(d7, d12, d15, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (142.0, 10.0, 1.49782),  # 1
        (-1659.867, 25.913, None),
        (130.0, 4.0, 1.79631),
        (80.0, 10.0, 1.5186),
        (716.103, 9.167, None),  # 5
        (-580.0, 4.0, 1.7847),
        (10405.545, d7, None),
        (-1000.0, 3.38, 1.67003),
        (62.0, 7.0, None),
        (-68.0, 3.38, 1.6935),  # 10
        (81.0, 4.72, 1.84666),
        (-451.201, d12, None),
        (195.0, 6.0, 1.5186),
        (-47.0, 3.78, 1.80384),
        (-83.885, d15, None),  # 15
        (78.0, 6.75, 1.49782),
        (-455.675, 12.5, None),
        (260.0, 4.05, 1.7552),
        (144.217, 55.35, None),
        (165.375, 5.4, 1.60717),  # 20
        (-659.505, 5.8, None),
        (-53.7, 4.05, 1.54814),
        (-106.553, d23, None),  # 23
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
