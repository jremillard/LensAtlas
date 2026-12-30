"""Binocular objective with steadied picture, 4 elements, 248.8 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (96.793, 8.0, 1.497),  # 1
    (-142.778, 0.23, None),
    (-131.947, 4.1, 1.8061),
    (-282.095, 33.0, None),
    (56.962, 5.0, 1.60311),  # 5
    (151.335, 7.5, None),
    (139.06, 2.0, 1.65844),
    (43.334, 45.0, None),
    (0.0, 1.6, 1.51633),
    (0.0, 3.3, 1.4165),  # 10
    (0.0, 1.6, 1.51633),
    (0.0, 10.0, None),
    (0.0, 120.0, 1.56883),
    (0.0, 25.40345, None),  # 14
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
