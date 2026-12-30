"""Zoom projection lens, 14 elements, focal length 1 to 1.3, f/1.63 to 2.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d11, d14, d16, d23, d27
    1: (0.842, 0.094, 0.98, 0.01, 0.012, -0.0006716273),
    2: (0.455, 0.338, 0.41, 0.501, 0.234, -0.001278556),
}


def rows(d6, d11, d14, d16, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (2.135, 0.296, 1.7725),  # 1
        (7.386, 0.01, None),
        (2.109, 0.069, 1.6968),
        (0.923, 0.449, None),
        (-2.51, 0.053, 1.62041),  # 5
        (1.688, d6, None),
        (-4.843, 0.057, 1.84666),
        (1.538, 0.344, 1.7495),
        (-2.805, 0.007, None),
        (2.541, 0.239, 1.83481),  # 10
        (-3.774, d11, None),
        (1.059, 0.072, 1.6968),
        (0.772, 0.121, 1.68893),
        (1.003, d14, None),
        (44.014, 0.067, 1.6968),  # 15
        (-3.015, d16, None),
        (2.167, 0.049, 1.51742),
        (1.202, 0.172, None),
        (-0.728, 0.046, 1.80518),
        (2.442, 0.313, 1.43875),  # 20
        (-1.014, 0.01, None),
        (13.127, 0.304, 1.6968),
        (-1.332, d23, None),
        (1.946, 0.232, 1.834),
        (0.0, 0.404, None),  # 25
        (0.0, 1.05, 1.51633),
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
print(json.dumps(out))
