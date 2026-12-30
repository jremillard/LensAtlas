"""Projection lens, 18 elements, 10 to 15.16 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 0.5  # no value depends on it

POSITIONS = {  # d11, d13, d15, d21, d39
    1: (23.5793, 2.7621, 14.3148, 1.1958, -0.00115),
    2: (9.2258, 7.3108, 7.905, 17.4104, -0.01373),
    3: (1.0456, 8.6182, 6.8364, 25.3518, -0.022954),
}


def rows(d11, d13, d15, d21, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, index."""
    return [
        (40.7791, 4.5573, 1.48749),  # 1
        (216.2678, 0.1497, None),
        (33.0429, 1.2576, 1.618),
        (15.871, 5.2943, None),
        (167.7705, 1.0779, 1.618),  # 5
        (18.2551, 4.6726, None),
        (-48.459, 0.8384, 1.7725),
        (36.4235, 1.64133, None),
        (27.0783, 1.1438, 1.80518),
        (18.4794, 7.7009, 1.56732),  # 10
        (-27.8512, d11, None),
        (-31.5151, 0.9282, 1.56384),
        (69.1095, d13, None),
        (-46.9436, 2.1153, 1.51742),
        (-31.6058, d15, None),  # 15
        (56.6095, 3.172, 1.497),
        (-49.1548, 0.1465, None),
        (88.8389, 1.0091, 1.7552),
        (28.6964, 0.0984, None),
        (30.0492, 3.071, 1.7432),  # 20
        (1044.9703, d21, None),
        (99.8123, 0.7486, 1.48749),
        (20.9293, 1.3722, None),
        (0.0, 7.3986, None),
        (25.4958, 2.2186, 1.69895),  # 25
        (918.1326, 14.2754, None),
        (26.8003, 0.5988, 1.48749),
        (13.2243, 4.0701, None),
        (45.8951, 4.4895, 1.497),
        (-13.7727, 0.2782, None),  # 30
        (-12.678, 0.5869, 1.834),
        (34.9578, 0.4349, None),
        (53.7178, 2.9066, 1.497),
        (-27.123, 0.0899, None),
        (47.0731, 5.017, 1.497),  # 35
        (-16.0495, 6.3175, None),
        (0.0, 34.8824, 1.51633),
        (0.0, 0.8983, 1.50847),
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
