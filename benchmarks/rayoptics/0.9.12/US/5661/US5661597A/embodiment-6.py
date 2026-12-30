"""Binocular objective with steadied picture, 4 elements, 250 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (93.223, 10.13, 1.497),  # 1
    (-68.583, 0.09, None),
    (-69.426, 4.1, 1.60311),
    (-370.856, 32.32, None),
    (73.172, 3.68, 1.60311),  # 5
    (138.552, 13.27, None),
    (101.885, 2.0, 1.6393),
    (45.875, 45.08, None),
    (0.0, 1.6, 1.51633),
    (0.0, 3.3, 1.4165),  # 10
    (0.0, 1.6, 1.51633),
    (0.0, 10.0, None),
    (0.0, 120.0, 1.62004),
    (0.0, 20.84291, None),  # 14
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
