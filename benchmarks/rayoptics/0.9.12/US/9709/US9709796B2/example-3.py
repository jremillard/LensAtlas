"""Endoscope objective, 4 elements, 0.73 mm, f/5.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.036  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (18.2195, 0.45, 1.883),  # 1
    (0.7914, 0.37, None),
    (0.0, 2.0, 2.0033),
    (0.0, 0.4236, None),
    (0.0, 0.7, 1.89286),  # 5
    (0.0, 0.0, None),
    (0.0, 0.035, None),
    (0.0, 0.6, 1.69895),
    (-1.7813, 0.3, None),
    (1.5842, 0.72, 1.497),  # 10
    (-1.1904, 0.37, 1.92286),
    (-2.8769, 0.5111, None),
    (0.0, 1.05, 1.5592),
    (0.0, 1.15, 1.5592),
    (0.0, 0.15, 1.51633),  # 15
    (0.0, 0.0429, None),  # 16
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
