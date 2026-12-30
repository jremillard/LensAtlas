"""Projection lens, 18 elements, 10 to 16.4 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 0.5  # no value depends on it

POSITIONS = {  # d11, d13, d15, d21, d39
    1: (21.6386, 2.5044, 11.7104, 0.3897, 0.003441),
    2: (12.3787, 2.0625, 9.3345, 12.4674, -0.009475),
    3: (3.532, 2.0484, 5.714, 24.9486, -0.027255),
}


def rows(d11, d13, d15, d21, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, index."""
    return [
        (52.7511, 3.7664, 1.51633),  # 1
        (-179.0013, 0.1304, None),
        (41.9573, 1.0955, 1.497),
        (17.5693, 3.0706, None),
        (73.2743, 0.939, 1.497),  # 5
        (22.62, 4.2524, None),
        (-26.6171, 0.7303, 1.80518),
        (48.6226, 2.9822, None),
        (-73.607, 0.7971, 1.48749),
        (62.6373, 3.7971, 1.8061),  # 10
        (-27.1619, d11, None),
        (-21.3014, 0.8085, 1.48749),
        (42.5918, d13, None),
        (55.207, 6.9495, 1.7859),
        (-34.1978, d15, None),  # 15
        (199.8885, 3.261, 1.51633),
        (-30.1092, 0.1304, None),
        (-28.275, 0.879, 1.7552),
        (-182.1918, 3.4555, None),
        (91.3653, 3.2603, 1.497),  # 20
        (-43.7151, d21, None),
        (0.0, 3.8397, None),
        (-30.5677, 0.5216, 1.51633),
        (12.1529, 0.1454, None),
        (13.5053, 3.2603, 1.76182),  # 25
        (36.8959, 10.1472, None),
        (58.9625, 3.2603, 1.497),
        (-13.6149, 0.4719, None),
        (-14.8476, 0.5112, 1.834),
        (44.4103, 0.2475, None),  # 30
        (71.3901, 3.2603, 1.48749),
        (-23.885, 0.0783, None),
        (46.3156, 3.2603, 1.497),
        (-34.9073, 0.2087, None),
        (29.5036, 3.2603, 1.51633),  # 35
        (-312.5146, 5.7148, None),
        (0.0, 30.3856, 1.51633),
        (0.0, 0.7825, 1.50847),
        (0.0, d39, None),  # 39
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
