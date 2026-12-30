"""Zoom lens, 13 elements, 82.6 to 234 mm, f/4.6 to 5.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d13, d20, d25
    1: (3.3, 2.5, 29.756, 18.926, 29.185327),
    2: (28.301, 4.0, 11.469, 8.308, 51.295263),
    3: (41.7, 7.5, 1.306, 0.874, 70.14755),
}


def rows(d5, d9, d13, d20, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (58.9, 1.7, 1.61293),  # 1
        (34.284, 6.46, 1.4931),
        (-300.89, 0.1, None),
        (63.185, 3.82, 1.4931),
        (98.931, d5, None),  # 5
        (-74.716, 1.83, 1.713),
        (29.553, 1.0, None),
        (23.424, 1.215, 1.51728),
        (39.791, d9, None),
        (36.855, 1.215, 1.51728),  # 10
        (21.931, 1.0, None),
        (29.252, 2.75, 1.67339),
        (212.765, d13, None),
        (0.0, 1.38, None),
        (62.924, 1.3, 1.84666),  # 15
        (28.043, 2.46, None),
        (45.986, 2.84, 1.5168),
        (-86.763, 0.4, None),
        (32.661, 4.55, 1.5168),
        (-50.825, d20, None),  # 20
        (149.097, 1.08, 1.713),
        (24.519, 1.54, None),
        (-121.815, 3.48, 1.67339),
        (-18.056, 1.13, 1.7545),
        (0.0, d25, None),  # 25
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
