"""Projection lens, 7 elements, 1 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (5.9059, 0.2244, 1.80401),  # 1
    (0.0, 0.6778, None),
    (2.035, 0.2253, 1.92287),
    (0.0, 0.0352, None),
    (-17.7511, 0.0901, 1.83481),  # 5
    (0.6012, 0.8617, None),
    (0.0, 0.5814, None),
    (-3.8546, 0.1451, 1.92287),
    (5.3704, 0.0334, None),
    (0.0, 0.3362, 1.51633),  # 10
    (-1.2817, 0.0297, None),
    (6.1834, 0.3804, 1.51633),
    (-1.7579, 0.0279, None),
    (2.7697, 0.3155, 1.58913),
    (-5.3382, 0.3065, None),  # 15
    (0.0, 1.7577, 1.63854),
    (0.0, 0.491, None),
    (0.0, 0.0992, 1.51633),
    (0.0, 0.064, None),  # 19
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
