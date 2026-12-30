"""Endoscope objective, 5 elements, 0.727 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.036  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.08, 1.51633),  # 1
    (0.44, 0.2239, None),
    (0.5969, 0.199, 1.78472),
    (0.0, 0.0155, None),
    (0.0, 0.08, 1.51633),  # 5
    (0.0, 0.04, None),
    (-0.7168, 0.06, 1.78472),
    (0.2927, 0.2882, 1.6968),
    (-0.5898, 0.3002, None),
    (1.0095, 0.8185, 1.72916),  # 10
    (0.0, 0.1601, 1.54814),
    (0.0, 0.3202, 1.514),
    (0.0, 0.1501, 1.497),
    (0.0, 0.037, None),  # 14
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
