"""Projection lens, 7 elements, 1 mm, f/2.34. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (4.5624, 0.206, 1.804),  # 1
    (-55.4302, 0.5163, None),
    (1.6761, 0.1985, 1.92287),
    (6.9088, 0.0405, None),
    (0.0, 0.0824, 1.804),  # 5
    (0.5592, 0.7743, None),
    (0.0, 0.4501, None),
    (-2.7458, 0.1251, 1.92287),
    (5.0818, 0.0423, None),
    (-6.7441, 0.3021, 1.51633),  # 10
    (-1.1212, 0.0314, None),
    (6.0229, 0.3917, 1.51633),
    (-1.4497, 0.0247, None),
    (2.3799, 0.2925, 1.58913),
    (-4.4021, 0.2883, None),  # 15
    (0.0, 1.6064, 1.63854),
    (0.0, 0.4487, None),
    (0.0, 0.0906, 1.51633),
    (0.0, 0.058, None),  # 19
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
