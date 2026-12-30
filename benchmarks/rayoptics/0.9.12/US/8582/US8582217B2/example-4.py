"""Endoscope objective, 7 elements, 0.38 mm, f/5.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.019  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (3.149, 0.3, 2.00178),  # 1
    (0.625, 0.29, None),
    (-3.207, 0.25, 2.0033),
    (1.159, 0.5, None),
    (0.0, 0.4, None),  # 5
    (-2.19, 0.5, 1.883),
    (-1.346, 0.05, None),
    (0.0, 0.65, 1.64769),
    (-1.484, 0.05, None),
    (0.0, 0.6, 1.51965),  # 10
    (0.0, 0.05, None),
    (2.179, 0.88, 1.72916),
    (-0.966, 0.3, 1.92286),
    (1.182, 0.6, 1.883),
    (-7.929, 0.25, None),  # 15
    (0.0, 0.5, 1.51633),
    (0.0, 0.01, 1.51),
    (0.0, 0.5, 1.51633),
    (0.0, -0.02577, None),  # 19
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
