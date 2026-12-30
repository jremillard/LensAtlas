"""Zoom lens, 13 elements, 1 to 5.7 mm, f/2 to 2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.051  # no value depends on it

POSITIONS = {  # d5, d10, d12, d27
    1: (0.16, 2.03, 0.17, 0.754142),
    2: (1.32, 0.62, 0.42, 0.754824),
    3: (1.93, 0.29, 0.14, 0.761285),
}


def rows(d5, d10, d12, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (12.76, 0.138, 1.80518),  # 1
        (3.392, 0.596, 1.62299),
        (-8.308, 0.027, None),
        (2.439, 0.374, 1.6968),
        (6.489, d5, None),  # 5
        (5.718, 0.111, 1.7725),
        (1.048, 0.27, None),
        (-1.298, 0.097, 1.7725),
        (1.299, 0.291, 1.80518),
        (-7.253, d10, None),  # 10
        (-2.354, 0.111, 1.6968),
        (-226.078, d12, None),
        (5.231, 0.319, 1.6968),
        (-2.234, 0.457, None),
        (0.0, 0.305, None),  # 15
        (4.001, 0.319, 1.58913),
        (-7.487, 0.187, None),
        (-1.322, 0.111, 1.80518),
        (-2.114, 0.02, None),
        (1.596, 0.402, 1.51742),  # 20
        (-6.11, 0.399, None),
        (3.717, 0.111, 1.80518),
        (1.058, 0.101, None),
        (2.226, 0.346, 1.56732),
        (-2.355, 0.749, None),  # 25
        (0.0, 0.638, 1.51633),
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
