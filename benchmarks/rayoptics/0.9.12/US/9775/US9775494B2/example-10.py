"""Endoscope objective, 4 elements, 1 mm, f/4.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.7091, 1.883),  # 1
    (1.5748, 1.2402, None),
    (0.0, 0.7091, 1.51633),
    (0.0, 0.0709, None),
    (0.0, 4.1075, 1.883),  # 5
    (0.0, 0.0, None),
    (0.0, 0.3344, None),
    (4.7563, 1.4638, 1.755),
    (-4.7563, 0.1064, None),
    (0.0, 1.0636, 1.521),  # 10
    (0.0, 0.1418, None),
    (2.6909, 1.7969, 1.58913),
    (-2.0324, 0.5318, 1.92286),
    (-12.6152, 0.6184, None),
    (0.0, 0.6205, 1.883),  # 15
    (0.0, 0.0177, 1.513),
    (0.0, 0.7091, 1.61062),
    (0.0, -0.038044, None),  # 18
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
