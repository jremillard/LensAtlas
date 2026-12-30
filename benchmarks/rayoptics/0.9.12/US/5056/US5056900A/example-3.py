"""Zoom lens, 13 elements, 1 to 5.7 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d27
    1: (0.17, 2.56, 0.14, 0.942712),
    2: (1.75, 0.59, 0.52, 0.946896),
    3: (2.38, 0.28, 0.22, 0.93094),
}


def rows(d5, d10, d12, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (9.591, 0.159, 1.80518),  # 1
        (3.783, 0.736, 1.51633),
        (-8.67, 0.027, None),
        (2.936, 0.43, 1.63854),
        (9.488, d5, None),  # 5
        (10.577, 0.111, 1.6968),
        (1.171, 0.34, None),
        (-1.617, 0.111, 1.6968),
        (1.617, 0.333, 1.84666),
        (0.0, d10, None),  # 10
        (-2.993, 0.111, 1.7725),
        (-26.653, d12, None),
        (7.393, 0.277, 1.67003),
        (-2.989, 0.458, None),
        (0.0, 0.347, None),  # 15
        (3.734, 0.333, 1.71999),
        (-4.903, 0.116, None),
        (-2.02, 0.111, 1.80518),
        (1884.711, 0.138, None),
        (3.807, 0.338, 1.63854),  # 20
        (-3.807, 0.964, None),
        (2.026, 0.111, 1.80518),
        (1.307, 0.083, None),
        (2.525, 0.333, 1.62374),
        (-4.651, 0.555, None),  # 25
        (0.0, 0.833, 1.51633),
        (0.0, d27, None),  # 27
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
