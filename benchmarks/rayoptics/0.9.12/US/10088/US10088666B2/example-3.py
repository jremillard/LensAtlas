"""Endoscope zoom objective, 8 elements, 0.96 to 1.32 mm, f/6.9 to 8.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.048  # no value depends on it

POSITIONS = {  # d6, d14
    1: (1.235, 0.085),
    2: (0.094, 1.227),
}


def rows(d6, d14):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.341, 1.883),  # 1
        (1.297, 0.37, None),
        (-11.97, 0.386, 1.5927),
        (-3.153, 0.291, None),
        (-1.003, 0.619, 1.7725),  # 5
        (-1.238, d6, None),
        (0.0, 0.105, None),
        (1.254, 0.817, 1.883),
        (1.227, 0.199, None),
        (5.125, 0.256, 1.84666),  # 10
        (0.922, 0.543, 1.7725),
        (-2.153, 0.065, None),
        (-6.885, 0.256, 1.84666),
        (-10.262, d14, None),
        (3.747, 0.353, 1.51742),  # 15
        (0.0, 0.589, None),
        (0.0, 0.852, 1.51407),
        (0.0, 0.256, 1.51),
        (0.0, 0.051, None),  # 19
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
