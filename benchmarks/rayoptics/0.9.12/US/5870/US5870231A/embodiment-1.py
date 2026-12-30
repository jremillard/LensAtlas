"""Zoom lens, 12 elements, 9.111 to 71.784 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 12
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d11, d18, d26
    1: (1.5, 38.8934, 6.3241, 4.481855),
    2: (23.9493, 16.4476, 1.5942, 9.210313),
    3: (38.8934, 1.5, 2.5239, 8.283022),
}


def rows(d5, d11, d18, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (73.7539, 2.0, 1.81264),  # 1
        (45.5015, 6.7348, 1.57098),
        (5906.5945, 0.1, None),
        (37.5124, 4.7882, 1.57098),
        (85.2972, d5, None),  # 5
        (92.0724, 1.2, 1.60548),
        (10.8422, 6.7907, None),
        (-22.5869, 1.2, 1.60548),
        (43.6931, 0.15, None),
        (24.6146, 5.0, 1.84281),  # 10
        (85.1768, d11, None),
        (0.0, 1.0, None),
        (121.6395, 2.5, 1.6052),
        (-40.0294, 0.15, None),
        (19.911, 6.5, 1.6052),  # 15
        (-249.2357, 2.577, None),
        (-42.627, 1.0, 1.85504),
        (75.3501, d18, None),
        (35.5656, 6.5006, 1.67158),
        (16.8551, 1.3634, None),  # 20
        (45.5948, 2.5, 1.6052),
        (-34.5358, 0.8734, None),
        (15.7466, 6.5, 1.6052),
        (44.1299, 2.0, None),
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
