"""Endoscope objective, 10 elements, 1 to 0.999 mm, f/3.755 to 3.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d11
    1: (0.48991, 3.25356),
    2: (1.03205, 2.71142),
}


def rows(d8, d11):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.6321, 1.883),  # 1
        (1.8812, 0.6957, None),
        (0.0, 0.0158, None),
        (0.0, 0.9482, 1.521),
        (0.0, 0.3161, None),  # 5
        (-5.3755, 0.4741, 1.883),
        (3.2188, 0.7902, 1.58144),
        (-32.1823, d8, None),
        (3.9802, 1.1062, 1.58267),
        (-2.0251, 0.6321, 1.816),  # 10
        (-54.4755, d11, None),
        (0.0, 0.158, None),
        (11.0632, 0.4741, 1.883),
        (1.7988, 0.9482, 1.80518),
        (6.186, 0.079, None),  # 15
        (2.7854, 1.2643, 1.58144),
        (-4.4702, 0.1264, None),
        (3.3806, 1.2643, 1.51823),
        (-1.8964, 0.4741, 1.92286),
        (-20.5234, 0.7428, None),  # 20
        (0.0, 0.0474, None),
        (0.0, 0.0522, 1.53),
        (0.0, 5.7019, 1.72916),
        (0.0, 0.0158, 1.51),
        (0.0, 0.7902, 1.6135),  # 25
        (0.0, 0.3161, None),  # 26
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
