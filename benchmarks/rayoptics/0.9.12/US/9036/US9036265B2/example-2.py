"""Telephoto lens, 15 elements, 585.1 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (231.936, 19.37, 1.497),  # 1
    (-832.138, 42.11, None),
    (150.208, 14.22, 1.497),
    (2233.737, 2.67, None),
    (-937.909, 5.9, 1.83481),  # 5
    (242.16, 39.21, None),
    (114.021, 14.31, 1.43387),
    (5076.068, 0.5, None),
    (83.383, 5.0, 1.51633),
    (64.57, 45.77, None),  # 10
    (542.338, 5.22, 1.80518),
    (-259.855, 3.3, 1.83481),
    (131.034, 88.42, None),
    (0.0, 10.55, None),
    (129.417, 2.0, 1.84666),  # 15
    (67.394, 11.02, 1.60311),
    (-398.893, 11.22, None),
    (98.335, 3.79, 1.84666),
    (-615.504, 1.65, 1.60311),
    (48.88, 3.88, None),  # 20
    (-153.84, 1.6, 1.804),
    (107.741, 1.29, None),
    (101.203, 3.0, 1.72),
    (-655.824, 42.0, None),
    (71.399, 4.27, 1.7495),  # 25
    (676.944, 1.9, 1.84666),
    (104.236, 83.15, None),  # 27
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
