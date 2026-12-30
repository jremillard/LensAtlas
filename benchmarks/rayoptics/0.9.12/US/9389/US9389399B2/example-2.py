"""Camera lens, 16 elements, 1 mm, f/1.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (5.556584, 0.3611, 1.7725),  # 1
    (14.140638, 0.0278, None),
    (3.052426, 0.1, 1.618),
    (1.301315, 0.8444, None),
    (3.095693, 0.0833, 1.80809),  # 5
    (1.218814, 0.2866, None),
    (13.671105, 0.0833, 1.497),
    (1.678148, 0.7411, None),
    (18.86077, 0.5555, 1.8061),
    (-1.059748, 0.0833, 1.71736),  # 10
    (-8.377437, 0.0167, None),
    (16.673103, 0.2111, 1.84661),
    (-5.345223, 0.4244, None),
    (-2.508076, 0.0833, 1.83481),
    (2.508076, 0.3055, 1.84139),  # 15
    (-3.005263, 0.1305, None),
    (0.0, 0.2411, None),
    (1.462289, 0.1389, 1.51633),
    (2.029938, 0.2795, None),
    (2.872447, 0.0833, 1.80518),  # 20
    (1.345336, 0.4, 1.497),
    (-5.805069, 0.0744, None),
    (2.145907, 0.0833, 1.80518),
    (1.454239, 0.0989, None),
    (2.828805, 0.5, 1.497),  # 25
    (-1.167795, 0.0833, 1.80518),
    (-2.751227, 0.0378, None),
    (27.543948, 0.2111, 1.72342),
    (-3.8583, 1.3888, None),
    (0.0, 0.1278, 1.5168),  # 30
    (0.0, 0.3709, None),  # 31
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
