"""Telephoto lens, 14 elements, 300 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (96.18, 19.43, 1.43387),  # 1
    (-711.77, 1.23, None),
    (98.44, 19.13, 1.497),
    (-272.22, 0.06, None),
    (-271.04, 5.63, 1.7725),  # 5
    (252.88, 0.51, None),
    (64.31, 6.14, 1.56873),
    (51.74, 21.42, None),
    (2696.29, 6.14, 1.80518),
    (-184.77, 2.56, 1.56873),  # 10
    (152.12, 50.52, None),
    (-161.23, 5.11, 1.497),
    (-60.17, 1.84, 1.874),
    (91.38, 5.11, 1.497),
    (-403.38, 1.82, None),  # 15
    (0.0, 1.23, 1.51633),
    (0.0, 1.53, 1.40586),
    (0.0, 1.23, 1.51633),
    (0.0, 3.27, None),
    (316.69, 4.3, 1.497),  # 20
    (-87.99, 1.7, None),
    (-49.39, 1.53, 1.69895),
    (71.98, 4.6, 1.7725),
    (257.34, 21.49, None),
    (-542.73, 6.14, 1.801),  # 25
    (-66.92, 0.1, None),
    (189.71, 4.09, 1.85026),
    (7990.34, 125.83696, None),  # 28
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
