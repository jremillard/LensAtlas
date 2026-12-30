"""Zoom projection lens, 14 elements, focal length 1 to 1.3, f/1.52 to 2.11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d11, d14, d16, d23, d27
    1: (0.786, 0.094, 1.005, 0.01, 0.015, -0.0008044215),
    2: (0.432, 0.357, 0.343, 0.541, 0.236, -0.0005174406),
}


def rows(d6, d11, d14, d16, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (2.14, 0.327, 1.7725),  # 1
        (7.509, 0.01, None),
        (2.097, 0.069, 1.6968),
        (0.863, 0.452, None),
        (-2.262, 0.053, 1.62041),  # 5
        (1.784, d6, None),
        (-5.232, 0.057, 1.84666),
        (1.423, 0.361, 1.7495),
        (-2.68, 0.007, None),
        (2.273, 0.238, 1.83481),  # 10
        (-4.178, d11, None),
        (1.257, 0.072, 1.6968),
        (0.878, 0.143, 1.68893),
        (1.112, d14, None),
        (55.924, 0.086, 1.6968),  # 15
        (-2.995, d16, None),
        (1.493, 0.049, 1.51742),
        (1.021, 0.195, None),
        (-0.745, 0.046, 1.80518),
        (2.525, 0.283, 1.43875),  # 20
        (-1.089, 0.01, None),
        (12.856, 0.32, 1.6968),
        (-1.29, d23, None),
        (1.995, 0.238, 1.834),
        (0.0, 0.42, None),  # 25
        (0.0, 1.051, 1.51633),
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
