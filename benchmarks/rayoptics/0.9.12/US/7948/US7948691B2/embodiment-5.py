"""Telephoto lens, 15 elements, 294.99 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (285.181, 10.7, 1.48749),  # 1
    (-365.28, 45.0, None),
    (77.2, 19.0, 1.43387),
    (-201.628, 0.12, None),
    (-211.919, 3.1, 1.65412),  # 5
    (185.49, 0.74, None),
    (68.27, 9.5, 1.43387),
    (241.309, 4.51, None),
    (49.323, 5.0, 1.51633),
    (36.974, 18.45, None),  # 10
    (-366.928, 4.05, 1.92286),
    (-98.774, 2.4, 1.7495),
    (101.913, 29.58, None),
    (0.0, 5.56, None),
    (153.525, 1.33, 1.84666),  # 15
    (52.297, 5.67, 1.6516),
    (-178.69, 10.22, None),
    (80.489, 3.59, 1.84666),
    (-117.581, 1.8, 1.72916),
    (38.409, 5.45, None),  # 20
    (-114.99, 1.7, 1.834),
    (105.792, 4.62, None),
    (83.144, 3.75, 1.80518),
    (-362.882, 3.23, None),
    (118.635, 5.83, 1.7495),  # 25
    (-68.316, 1.61, 1.92286),
    (-658.596, 6.39, None),
    (0.0, 2.0, 1.51633),
    (0.0, 59.361234, None),  # 29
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
