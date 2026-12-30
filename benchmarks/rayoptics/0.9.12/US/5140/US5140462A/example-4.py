"""Telephoto lens, 14 elements, 300 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (93.881, 19.0, 1.43387),  # 1
    (-688.067, 1.2, None),
    (96.924, 18.7, 1.497),
    (-266.781, 0.07, None),
    (-265.227, 5.5, 1.7725),  # 5
    (240.777, 0.5, None),
    (63.621, 6.0, 1.56873),
    (50.598, 23.87, None),
    (5592.156, 6.0, 1.80518),
    (-216.984, 2.5, 1.56873),  # 10
    (144.703, 53.96, None),
    (-157.856, 5.0, 1.56732),
    (-54.913, 1.8, 1.874),
    (107.744, 5.0, 1.497),
    (-392.038, 1.79, None),  # 15
    (0.0, 1.2, 1.51633),
    (0.0, 1.5, 1.40586),
    (0.0, 1.2, 1.51633),
    (0.0, 3.2, None),
    (361.833, 4.2, 1.497),  # 20
    (-84.502, 1.57, None),
    (-48.693, 1.5, 1.69895),
    (87.185, 4.5, 1.762),
    (268.024, 22.06, None),
    (-659.817, 6.0, 1.8061),  # 25
    (-67.396, 0.1, None),
    (195.86, 4.0, 1.85026),
    (46308.43, 125.958672, None),  # 28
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
