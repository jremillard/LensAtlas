"""Zoom lens, 12 elements, 72.43 to 202.65 mm, f/3.71 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d10, d21
    1: (1.88, 27.07, 48.289187),
    2: (31.65, 16.13, 51.731002),
    3: (45.29, 1.73, 64.669897),
}


def rows(d3, d10, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (81.035, 2.8, 1.7495),  # 1
        (43.482, 11.3, 1.603),
        (-325.457, d3, None),
        (-173.865, 1.94, 1.8061),
        (90.58, 3.42, None),  # 5
        (-70.018, 1.69, 1.6968),
        (57.59, 1.404, None),
        (54.869, 4.98, 1.80518),
        (-96.741, 1.99, 1.7725),
        (120.298, d10, None),  # 10
        (137.585, 3.89, 1.72),
        (-108.709, 0.1, None),
        (72.702, 7.4, 1.53113),
        (-53.859, 1.85, 1.80518),
        (299.247, 0.29, None),  # 15
        (31.521, 5.06, 1.51633),
        (88.374, 28.94, None),
        (63.852, 6.81, 1.59551),
        (-123.29, 4.913, None),
        (-24.866, 1.65, 1.7725),  # 20
        (-85.786, d21, None),  # 21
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
