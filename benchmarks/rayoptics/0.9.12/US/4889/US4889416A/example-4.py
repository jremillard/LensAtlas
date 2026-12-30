"""Zoom lens, 11 elements, 20.32 to 30.536 mm, f/2.1 to 3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d21
    1: (19.474, 14.87961),
    2: (3.592, 21.26263),
}


def rows(d6, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (53.144, 1.5, 1.834),  # 1
        (17.58, 4.861, None),
        (20.895, 2.165, 1.84666),
        (46.475, 1.126, None),
        (-114.97, 2.3, 1.7725),  # 5
        (77.571, d6, None),
        (417.998, 1.5, 1.84666),
        (37.7, 2.894, 1.7725),
        (-65.139, 0.525, None),
        (34.108, 2.128, 1.834),  # 10
        (80.389, 0.2, None),
        (16.021, 5.408, 1.804),
        (91.61, 1.701, None),
        (227.605, 1.4, 1.84666),
        (19.064, 2.687, None),  # 15
        (26.175, 1.4, 1.7552),
        (11.092, 3.554, None),
        (19.235, 3.013, 1.8061),
        (-56.231, 0.879, None),
        (-17.885, 2.0, 1.62004),  # 20
        (-27.619, d21, None),  # 21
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
