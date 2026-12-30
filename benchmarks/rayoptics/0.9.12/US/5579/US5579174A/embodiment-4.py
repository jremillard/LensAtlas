"""Endoscope objective, 4 elements, 1.16 mm, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.058  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3, 1.51633),  # 1
    (1.006, 0.09, None),
    (0.0, 0.03, None),
    (-4.149, 0.5, 1.72916),
    (-0.499, 0.07, None),  # 5
    (5.555, 0.26, 1.80518),
    (0.866, 0.42, 1.6968),
    (1.459, 0.27, None),
    (0.0, 0.6, 1.53),
    (0.0, 0.4, 1.54),  # 10
    (0.0, 0.007458, None),  # 11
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
