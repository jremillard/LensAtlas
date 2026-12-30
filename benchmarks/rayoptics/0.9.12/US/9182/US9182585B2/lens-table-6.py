"""Endoscope objective, 9 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.6278, 1.883),  # 1
    (2.0066, 0.6489, None),
    (0.0, 0.0471, None),
    (0.0, 0.9417, 1.518),
    (0.0, 0.1473, None),  # 5
    (-36.9819, 0.7582, 1.883),
    (2.493, 0.4976, None),
    (-7.9998, 0.609, 1.92286),
    (-3.2815, 0.5733, None),
    (-5.6123, 0.624, 1.51633),  # 10
    (-6.9299, 1.4464, None),
    (0.0, 0.0471, None),
    (-15.5514, 0.8969, 1.84666),
    (-1.3261, 0.3924, 2.0033),
    (-4.7763, 0.0314, None),  # 15
    (0.0, 0.0471, None),
    (22.597, 0.8137, 1.48749),
    (-2.3801, 0.0471, None),
    (15.69, 0.9006, 1.58913),
    (-2.0398, 0.4708, 1.92286),  # 20
    (-5.9644, 0.4377, None),
    (0.0, 0.0471, None),
    (0.0, 5.1529, 1.72916),
    (0.0, 1.2712, None),  # 24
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
