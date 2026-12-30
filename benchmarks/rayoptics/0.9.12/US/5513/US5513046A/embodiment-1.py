"""Photographic lens, 6 elements, 8.24 mm, f/1.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 0.41  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (20.378, 2.85, 1.755),  # 1
    (5594.112, 0.18, None),
    (13.877, 1.71, 1.49),
    (5.021, 5.03, None),
    (-6.338, 6.22, 1.713),  # 5
    (-10.12, 6.58, None),
    (80.292, 2.5, 1.80518),
    (9.806, 4.81, 1.71298),
    (-16.935, 0.15, None),
    (12.271, 3.5, 1.713),  # 10
    (67.431, 1.0, None),
    (0.0, 4.0, 1.5168),
    (0.0, 6.917932, None),  # 13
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
