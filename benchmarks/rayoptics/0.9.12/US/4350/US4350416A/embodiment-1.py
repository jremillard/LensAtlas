"""Zoom lens, 15 elements, 75.532 to 150 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d15, d27
    1: (3.794, 21.482, 6.161, 39.87542),
    2: (14.294, 14.459, 2.685, 39.87502),
    3: (24.794, 0.505, 6.138, 39.87463),
}


def rows(d5, d12, d15, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (72.103, 1.8, 1.80518),  # 1
        (42.437, 6.0, 1.62299),
        (155.302, 0.1, None),
        (78.339, 4.5, 1.62299),
        (-786.439, d5, None),  # 5
        (-472.427, 2.5, 1.80518),
        (-102.327, 1.2, None),
        (-119.002, 1.0, 1.6968),
        (53.678, 2.6, None),
        (-46.65, 1.0, 1.6968),  # 10
        (33.097, 2.8, 1.80518),
        (98.419, d12, None),
        (90.909, 3.9, 1.62299),
        (-38.949, 1.0, 1.80518),
        (-71.375, d15, None),  # 15
        (27.273, 4.0, 1.51112),
        (117.351, 0.2, None),
        (28.692, 4.0, 1.51112),
        (131.858, 3.5, None),
        (495.949, 2.0, 1.71735),  # 20
        (28.214, 15.7, None),
        (55.013, 4.0, 1.56732),
        (-52.646, 2.5, None),
        (-20.826, 1.5, 1.7725),
        (154.757, 3.0, None),  # 25
        (73.842, 4.0, 1.59551),
        (-62.938, d27, None),  # 27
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
