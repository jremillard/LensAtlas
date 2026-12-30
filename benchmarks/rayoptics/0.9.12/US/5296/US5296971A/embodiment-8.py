"""Endoscope objective, 4 elements, 1 mm, f/3.471. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3322, 1.883),  # 1
    (0.6118, 0.4124, None),
    (1.7056, 1.0839, 1.72916),
    (-1.2065, 0.0874, None),
    (0.0, 0.3497, 1.52287),  # 5
    (0.0, 0.0262, None),
    (0.0, 0.542, 1.52),
    (0.0, 0.0874, None),
    (1.8617, 0.7877, 1.618),
    (-0.8469, 0.175, 1.84666),  # 10
    (-3.5174, 0.0874, None),
    (0.0, 0.3497, 1.52287),
    (0.0, 0.3058, None),
    (0.0, 0.8741, 1.51633),
    (0.0, -0.09421939, None),  # 15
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
