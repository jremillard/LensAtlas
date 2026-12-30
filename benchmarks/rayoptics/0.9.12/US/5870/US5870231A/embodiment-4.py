"""Zoom lens, 12 elements, 9.21 to 71.921 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 12
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d11, d18, d26
    1: (1.5, 35.271, 5.4748, 6.59565),
    2: (21.7937, 14.9705, 2.8561, 9.218545),
    3: (35.271, 1.5, 7.0388, 5.032033),
}


def rows(d5, d11, d18, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (74.3743, 2.0, 1.81264),  # 1
        (45.0025, 7.4886, 1.59446),
        (-340.0089, 0.1, None),
        (40.8856, 4.8883, 1.49845),
        (120.1895, d5, None),  # 5
        (286.5521, 1.2, 1.57098),
        (13.0951, 5.6711, None),
        (-20.6424, 1.2, 1.53316),
        (31.3233, 0.15, None),
        (24.233, 2.4986, 1.84281),  # 10
        (61.6418, d11, None),
        (0.0, 1.0, None),
        (29.3495, 10.2289, 1.85649),
        (-73.85, 3.4469, None),
        (-13.7871, 1.5, 1.73429),  # 15
        (45.484, 0.3934, None),
        (36.3656, 5.1622, 1.4572),
        (-13.0126, d18, None),
        (95.1415, 2.5, 1.79025),
        (-45.4224, 1.7826, None),  # 20
        (-17.8303, 1.5, 1.84281),
        (-23.3514, 0.15, None),
        (28.7447, 12.5002, 1.74435),
        (155.6295, 2.0, None),
        (0.0, 5.0, 1.51825),  # 25
        (0.0, d26, None),  # 26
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
