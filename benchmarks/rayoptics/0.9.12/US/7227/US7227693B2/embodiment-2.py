"""Projection zoom lens, f/1.55 to 1.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d13, d18, d25
    1: (0.258, 0.45, 0.048, 0.03),
    2: (0.104, 0.29, 0.312, 0.08),
}


def rows(d8, d13, d18, d25):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (2.866, 0.188, 1.713),  # 1
        (9.844, 0.006, None),
        (2.002, 0.075, 1.8061),
        (0.842, 0.186, None),
        (1.64, 0.065, 1.56384),  # 5
        (0.973, 0.293, None),
        (-2.387, 0.061, 1.48749),
        (6.212, d8, None),
        (1.784, 0.22, 1.83481),
        (-4.216, 0.006, None),  # 10
        (1.231, 0.149, 1.834),
        (3.146, 0.054, 1.48749),
        (0.877, d13, None),
        (-1.988, 0.05, 1.51742),
        (-6.698, 0.007, None),  # 15
        (1.966, 0.228, 1.62041),
        (-0.91, 0.054, 1.80518),
        (-1.51, d18, None),
        (1.528, 0.052, 1.62004),
        (0.957, 0.262, None),  # 20
        (-0.669, 0.052, 1.84666),
        (3.213, 0.346, 1.58913),
        (-0.926, 0.006, None),
        (11.582, 0.245, 1.83481),
        (-1.997, d25, None),  # 25
        (2.294, 0.231, 1.834),
        (-24.099, 0.325, None),
        (0.0, 1.252, 1.5168),
        (0.0, 0.0, None),  # 29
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["image"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
