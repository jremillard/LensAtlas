"""Projection lens, 8 elements, 100 mm, f/7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (161.831, 2.5, 1.69895),  # 1
    (-230.303, 21.02, None),
    (-709.149, 5.07, 1.80518),
    (-50.002, 1.87, 1.7495),
    (106.436, 10.45, None),  # 5
    (-26.971, 3.75, 1.80518),
    (-348.129, 20.35, 1.56873),
    (-41.819, 0.62, None),
    (-141.815, 13.19, 1.56873),
    (-68.19, 0.62, None),  # 10
    (-927.409, 17.21, 1.51633),
    (-98.818, 0.62, None),
    (414.839, 16.98, 1.51633),
    (-175.857, 121.64, None),  # 14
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
