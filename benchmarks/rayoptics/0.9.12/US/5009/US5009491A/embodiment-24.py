"""Zoom lens, 12 elements, 9.75 to 28 mm, f/0.97 to 1.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.49  # no value depends on it

POSITIONS = {  # d5, d11, d22
    1: (29.676, 1.5, 0.1249246),
    2: (15.029, 9.5423, 0.1248609),
    3: (2.4, 29.455, 0.1249284),
}


def rows(d5, d11, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (269.288, 1.2, 1.7725),  # 1
        (63.861, 1.6, None),
        (-77.711, 1.2, 1.7725),
        (20.9, 2.7, 1.84666),
        (61.37, d5, None),  # 5
        (130.971, 1.1, 1.84666),
        (38.403, 4.1, 1.7725),
        (-43.427, 0.1, None),
        (34.696, 3.9, 1.7725),
        (-53.379, 1.1, 1.84666),  # 10
        (266.282, d11, None),
        (0.0, 1.5, None),
        (10.895, 5.0, 1.7725),
        (11.678, 2.9, None),
        (-41.199, 1.6, 1.7569),  # 15
        (10.002, 2.1, None),
        (-96.161, 1.9, 1.7725),
        (-16.345, 0.1, None),
        (14.663, 3.1, 1.7725),
        (-32.645, 1.0, None),  # 20
        (0.0, 8.5, 1.45851),
        (0.0, d22, None),  # 22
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
