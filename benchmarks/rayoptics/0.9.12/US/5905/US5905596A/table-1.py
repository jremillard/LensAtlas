"""Telecentric projection lens for liquid crystal panels, f = 101.6 mm, F/3.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d15
    1: (56.297, 45.956),
    2: (56.932, 53.69),
    3: (58.45, 72.209),
}


def rows(d11, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (62.32, 3.5, 1.48749),  # 1
        (27.601, 21.235, None),
        (96.697, 3.5, 1.48749),
        (50.662, 12.571, None),
        (299.95, 5.287, 1.7725),  # 5
        (-93.375, 5.982, None),
        (-48.34, 9.53, 1.62041),
        (-29.832, 5.0, 1.80518),
        (-38.864, 0.5, None),
        (-453.73, 5.0, 1.7432),  # 10
        (-152.5, d11, None),
        (-422.09, 3.5, 1.84666),
        (96.759, 7.499, None),
        (-299.47, 6.242, 1.7432),
        (-95.095, d15, None),  # 15
        (156.79, 16.424, 1.62041),
        (-218.49, 9.25, None),
        (0.0, 63.715, 1.51633),
        (0.0, 10.63741, None),  # 19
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
