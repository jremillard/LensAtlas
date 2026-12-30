"""Telephoto lens, 14 elements, 300 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (95.65, 19.43, 1.43387),  # 1
    (-741.73, 1.23, None),
    (96.99, 19.13, 1.497),
    (-271.67, 0.05, None),
    (-271.28, 5.63, 1.7725),  # 5
    (251.37, 0.51, None),
    (63.25, 6.14, 1.56873),
    (50.52, 26.68, None),
    (-9263.01, 6.14, 1.80518),
    (-154.19, 2.56, 1.56873),  # 10
    (132.0, 47.14, None),
    (-139.34, 5.11, 1.497),
    (-56.66, 1.84, 1.874),
    (111.76, 5.11, 1.497),
    (-211.44, 1.82, None),  # 15
    (0.0, 1.23, 1.51633),
    (0.0, 1.53, 1.40586),
    (0.0, 1.23, 1.51633),
    (0.0, 3.27, None),
    (229.36, 4.3, 1.497),  # 20
    (-96.85, 4.64, None),
    (-49.51, 1.53, 1.69895),
    (71.51, 4.6, 1.7725),
    (251.81, 21.36, None),
    (-411.68, 6.14, 1.801),  # 25
    (-64.93, 0.1, None),
    (192.44, 4.09, 1.85026),
    (-24062.97, 123.427208, None),  # 28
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
