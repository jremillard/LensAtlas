"""Zoom lens, 15 elements, 85 to 250 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d15, d26
    1: (1.03, 45.0, 16.71, 54.03743),
    2: (32.28, 27.54, 3.0, 53.92019),
    3: (48.06, 1.49, 13.27, 53.91178),
}


def rows(d5, d12, d15, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (152.515, 6.27, 1.48749),  # 1
        (-291.307, 0.59, None),
        (121.674, 5.8, 1.62041),
        (-222.315, 2.41, 1.78472),
        (583.052, d5, None),  # 5
        (-569.43, 1.7, 1.56873),
        (83.352, 2.0, None),
        (0.0, 4.0, 1.76182),
        (-52.45, 1.5, 1.618),
        (69.088, 4.51, None),  # 10
        (-47.831, 1.7, 1.56873),
        (-267.438, d12, None),
        (158.234, 5.52, 1.62012),
        (-35.438, 1.51, 1.72151),
        (-94.092, d15, None),  # 15
        (42.042, 5.67, 1.49831),
        (-325.217, 0.6, None),
        (37.123, 10.6, 1.54739),
        (-107.794, 2.52, 1.8061),
        (28.663, 39.0, None),  # 20
        (100.383, 7.17, 1.59551),
        (-43.65, 3.0, None),
        (-38.74, 2.05, 1.72),
        (91.922, 7.5, None),
        (78.964, 6.0, 1.56384),  # 25
        (-200.325, d26, None),  # 26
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
