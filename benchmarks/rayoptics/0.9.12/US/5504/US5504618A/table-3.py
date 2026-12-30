"""Ultraviolet warning lens with filter crystals, 120 degrees, f/0.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (86.13902, 4.1148, 1.4584),  # 1
    (22.9743, 23.495, None),
    (106.47934, 20.71878, 1.4584),
    (-42.01668, 1.778, None),
    (66.9544, 25.019, 1.51),  # 5
    (-66.9544, 0.508, None),
    (31.8516, 15.79372, 1.4584),
    (0.0, 0.254, 1.3),
    (0.0, 0.1016, 1.48),
    (0.0, 8.13308, 1.54),  # 10
    (0.0, 0.3302, 1.3),
    (0.0, 5.588, 1.4584),
    (0.0, 5.718381, None),  # 13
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
