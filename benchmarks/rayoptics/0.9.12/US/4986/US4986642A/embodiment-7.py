"""Endoscope objective, 6 elements, 1 mm, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1124, 1.883),  # 1
    (0.3826, 0.1566, None),
    (0.7213, 0.3147, 1.72825),
    (-0.5618, 0.0899, 1.72916),
    (1.729, 0.2885, None),  # 5
    (0.0, 0.0225, None),
    (1.9806, 0.1798, 1.51633),
    (-0.621, 0.0225, None),
    (1.4344, 0.2247, 1.51633),
    (-0.8141, 0.0718, None),  # 10
    (-0.5977, 0.1124, 1.84666),
    (-2.1423, 0.2247, None),
    (0.0, 0.6742, 1.51633),
    (0.0, 1.9101, 1.68893),
    (0.0, 0.1348, 1.51633),  # 15
    (0.0, -0.153791, None),  # 16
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
