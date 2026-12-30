"""Endoscope objective, 4 elements, 1 mm, f/4.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.7151, 1.883),  # 1
    (1.6305, 1.2317, None),
    (0.0, 0.7151, 1.51633),
    (0.0, 0.0715, None),
    (0.0, 4.1421, 1.883),  # 5
    (0.0, 0.0, None),
    (0.0, 0.2647, None),
    (5.3567, 1.002, 1.755),
    (-4.4586, 0.1073, None),
    (0.0, 1.0726, 1.521),  # 10
    (0.0, 0.143, None),
    (3.4196, 1.9581, 1.72916),
    (-1.6984, 0.5363, 1.92286),
    (-15.0024, 0.6204, None),
    (0.0, 0.6257, 1.883),  # 15
    (0.0, 0.0179, 1.513),
    (0.0, 0.7151, 1.61062),
    (0.0, -0.037783, None),  # 18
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
