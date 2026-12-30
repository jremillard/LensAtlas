"""Endoscope objective, 4 elements, 1 mm, f/4.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.5257, 1.883),  # 1
    (1.3088, 0.7804, None),
    (0.0, 0.5257, 1.51633),
    (0.0, 0.0526, None),
    (0.0, 3.045, 1.8061),  # 5
    (0.0, 0.0, None),
    (0.0, 0.0848, None),
    (3.741, 1.1367, 1.755),
    (-3.5359, 0.0789, None),
    (0.0, 0.7885, 1.521),  # 10
    (0.0, 0.1051, None),
    (2.3989, 1.5316, 1.58913),
    (-1.2564, 0.4164, 1.8081),
    (-33.5075, 0.6417, None),
    (0.0, 0.46, 1.51633),  # 15
    (0.0, 0.0131, 1.513),
    (0.0, 0.5257, 1.61062),
    (0.0, -0.051617, None),  # 18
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
