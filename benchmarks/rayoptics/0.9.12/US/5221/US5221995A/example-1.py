"""Zoom lens, 12 elements, 8.24 to 46.56 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 0.41  # no value depends on it

POSITIONS = {  # d5, d11, d13, d28
    1: (0.8, 21.88, 2.38, 7.699011),
    2: (18.18, 2.88, 4.0, 7.698412),
    3: (22.42, 1.76, 0.88, 7.69446),
}


def rows(d5, d11, d13, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (64.302, 1.5, 1.80518),  # 1
        (32.794, 8.06, 1.60311),
        (-2218.267, 0.1, None),
        (29.816, 5.17, 1.6968),
        (89.31, d5, None),  # 5
        (53.839, 1.0, 1.7725),
        (8.18, 4.25, None),
        (-22.22, 1.0, 1.7725),
        (33.489, 0.1, None),
        (18.842, 2.69, 1.84666),  # 10
        (-132.129, d11, None),
        (-27.391, 1.0, 1.76182),
        (8843.326, d13, None),
        (55.233, 5.5, 1.7725),
        (-21.688, 0.1, None),  # 15
        (15.967, 3.47, 1.6516),
        (278.837, 1.18, None),
        (-28.952, 3.7, 1.80518),
        (-294.547, 0.77, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 0.4, None),
        (0.0, 6.42, None),
        (19.433, 1.0, 1.80518),
        (9.628, 0.39, None),
        (12.472, 2.73, 1.6968),  # 25
        (-38.351, 0.5, None),
        (0.0, 4.7, 1.49782),
        (0.0, d28, None),  # 28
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
