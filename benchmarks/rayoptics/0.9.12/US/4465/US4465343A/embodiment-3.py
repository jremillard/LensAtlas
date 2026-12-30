"""Zoom lens, 11 elements, 24.5 to 49.1 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d18, d21
    1: (24.08, 3.57, 33.768492),
    2: (10.21, 8.75, 40.302048),
    3: (1.0, 17.49, 48.885741),
}


def rows(d8, d18, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (88.532, 4.5, 1.60311),  # 1
        (370.171, 0.18, None),
        (53.947, 1.4, 1.7885),
        (19.655, 8.2, None),
        (203.092, 1.2, 1.7885),  # 5
        (27.921, 5.46, None),
        (30.078, 3.5, 1.75),
        (71.061, d8, None),
        (61.542, 2.64, 1.60311),
        (-101.673, 0.1, None),  # 10
        (22.82, 3.11, 1.60311),
        (58.318, 3.35, None),
        (30.599, 2.0, 1.72),
        (59.932, 2.0, None),
        (-52.467, 2.8, 1.74),  # 15
        (21.308, 2.1, None),
        (-817.734, 3.4, 1.56567),
        (-21.194, d18, None),
        (48.178, 3.52, 1.60311),
        (-74.152, 0.8, 1.64769),  # 20
        (179.878, d21, None),  # 21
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
