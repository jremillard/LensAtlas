"""Telephoto lens, 9 elements, 293.3143 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (10000.0, 6.0, 1.51633),  # 1
    (10000.0, 1.0, None),
    (131.223, 15.5, 1.43387),
    (-456.958, 0.69, None),
    (109.758, 18.23, 1.497),  # 5
    (-503.471, 3.45, None),
    (-366.505, 5.55, 1.72047),
    (272.539, 31.3, None),
    (46.737, 6.1, 1.58913),
    (41.176, 17.08, None),  # 10
    (-209.801, 6.0, 1.80518),
    (-72.597, 2.5, 1.6134),
    (84.88, 33.2, None),
    (166.488, 2.5, 1.713),
    (56.556, 8.0, 1.618),  # 15
    (-276.571, 3.0, None),
    (0.0, 112.2066, None),  # 17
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
