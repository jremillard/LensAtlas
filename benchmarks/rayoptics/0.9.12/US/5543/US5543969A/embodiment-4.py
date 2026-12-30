"""Zoom lens, 10 elements, 6.2 to 18 mm, f/2 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d10, d20, d22
    1: (3.2, 23.88, 1.0, 5.4e-05),
    2: (12.39, 10.72, 4.97, 0.003625),
    3: (14.45, 4.06, 9.57, 0.002689),
}


def rows(d4, d10, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (30.068, 1.4, 1.80518),  # 1
        (19.874, 0.59, None),
        (25.14, 3.78, 1.58267),
        (-107.221, d4, None),
        (60.319, 1.0, 1.83481),  # 5
        (6.573, 2.71, None),
        (-16.257, 1.0, 1.804),
        (45.243, 0.1, None),
        (16.256, 2.9, 1.84666),
        (-41.887, d10, None),  # 10
        (-388.257, 3.9, 1.7495),
        (-25.427, 0.1, None),
        (16.085, 2.54, 1.7725),
        (-74.583, 0.32, None),
        (-28.012, 1.1, 1.84666),  # 15
        (28.012, 3.31, None),
        (25.756, 1.2, 1.80518),
        (13.011, 0.34, None),
        (19.623, 2.63, 1.7725),
        (-19.623, d20, None),  # 20
        (0.0, 23.0, 1.49782),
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
