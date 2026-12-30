"""Zoom projection lens, 13 elements, 1 to 1.2 mm, f/2 to 2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d12, d15, d17, d26
    1: (0.181, 0.566, 0.397, 0.26, 0.212098),
    2: (0.05, 0.335, 0.577, 0.442, 0.212261),
}


def rows(d8, d12, d15, d17, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.095, 1.71615),  # 1
        (-3.011, 0.006, None),
        (4.063, 0.046, 1.48914),
        (0.77, 0.215, None),
        (-1.096, 0.04, 1.8393),  # 5
        (1.705, 0.115, None),
        (3.396, 0.12, 1.81263),
        (-3.396, d8, None),
        (-25.142, 0.104, 1.71615),
        (-1.885, 0.006, None),  # 10
        (2.414, 0.099, 1.80831),
        (-8.685, d12, None),
        (2.756, 0.14, 1.77621),
        (-0.985, 0.04, 1.7231),
        (-12.321, d15, None),  # 15
        (1.114, 0.039, 1.85504),
        (0.745, d17, None),
        (-0.567, 0.046, 1.85504),
        (0.0, 0.22, 1.48914),
        (-0.705, 0.006, None),  # 20
        (0.0, 0.186, 1.77621),
        (-1.232, 0.022, None),
        (1.996, 0.178, 1.85504),
        (-17.052, 0.168, None),
        (0.0, 0.87, 1.51825),  # 25
        (0.0, d26, None),  # 26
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
