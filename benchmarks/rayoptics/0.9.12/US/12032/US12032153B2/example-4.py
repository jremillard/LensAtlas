"""Endoscope objective, 5 elements, 1 mm, f/4.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3819, 1.88815),  # 1
    (1.0411, 0.9072, None),
    (0.0, 0.9547, 1.523),
    (0.0, 0.3182, None),
    (7.1604, 1.5912, 1.88815),  # 5
    (-2.5519, 0.0477, None),
    (0.0, 0.0477, None),
    (0.0, 0.8548, None),
    (4.3737, 1.4798, 1.88815),
    (-1.5573, 0.5569, 1.97189),  # 10
    (0.0, 0.5137, None),
    (8.8633, 0.7956, 1.51825),
    (0.0, 0.0159, 1.515),
    (0.0, 0.7956, 1.6135),
    (0.0, 0.0, None),  # 15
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
