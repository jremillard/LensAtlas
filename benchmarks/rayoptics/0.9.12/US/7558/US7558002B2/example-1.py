"""Zoom projection lens, 14 elements, focal length 1 to 1.3, f/1.63 to 2.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d11, d14, d16, d23, d27
    1: (1.062, 0.095, 0.902, 0.031, 0.015, -0.00113222),
    2: (0.641, 0.299, 0.425, 0.421, 0.319, -0.001275056),
}


def rows(d6, d11, d14, d16, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (3.405, 0.245, 1.7725),  # 1
        (63.893, 0.01, None),
        (2.965, 0.069, 1.6968),
        (1.123, 0.401, None),
        (-3.025, 0.054, 1.618),  # 5
        (1.864, d6, None),
        (-26.423, 0.058, 1.84666),
        (1.545, 0.315, 1.64769),
        (-3.658, 0.007, None),
        (2.144, 0.264, 1.804),  # 10
        (-5.42, d11, None),
        (1.158, 0.073, 1.62041),
        (0.827, 0.22, 1.834),
        (0.892, d14, None),
        (4.077, 0.102, 1.72916),  # 15
        (-6.952, d16, None),
        (1.959, 0.037, 1.51742),
        (1.064, 0.208, None),
        (-0.744, 0.046, 1.7552),
        (2.547, 0.289, 1.43875),  # 20
        (-1.031, 0.01, None),
        (7.815, 0.297, 1.618),
        (-1.312, d23, None),
        (2.043, 0.254, 1.83481),
        (0.0, 0.434, None),  # 25
        (0.0, 1.058, 1.51633),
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
