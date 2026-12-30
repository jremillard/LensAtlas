"""Zoom lens, 23 elements, 8.26 to 412.96 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27
EPD = 0.41  # no value depends on it

POSITIONS = {  # d10, d17, d26, d45
    1: (5.99, 263.5, 4.91, 21.586887),
    2: (169.51, 40.13, 64.76, 21.586636),
    3: (179.24, 4.85, 90.32, 21.566406),
}


def rows(d10, d17, d26, d45):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (-3204.996, 4.4, 1.75519),  # 1
        (434.818, 8.0, None),
        (620.178, 16.5, 1.43387),
        (-1162.039, 36.52, None),
        (575.106, 17.0, 1.497),  # 5
        (-838.63, 0.25, None),
        (330.807, 19.0, 1.497),
        (-2044.964, 0.25, None),
        (172.038, 16.0, 1.5924),
        (302.597, d10, None),  # 10
        (258.962, 2.1, 1.88299),
        (46.4, 10.0, None),
        (-111.624, 2.05, 1.83499),
        (136.466, 7.7, None),
        (-53.612, 2.1, 1.80236),  # 15
        (92.346, 13.51, 1.84665),
        (-79.4, d17, None),
        (-325.547, 8.0, 1.56907),
        (-113.327, 0.2, None),
        (223.004, 2.3, 1.84665),  # 20
        (98.442, 13.5, 1.497),
        (-269.65, 0.2, None),
        (111.746, 12.8, 1.43426),
        (-338.524, 0.27, None),
        (193.594, 8.5, 1.43426),  # 25
        (-488.342, d26, None),
        (0.0, 10.16, None),
        (-63.05, 1.7, 1.72915),
        (30.963, 9.8, 1.84665),
        (160.613, 22.08, None),  # 30
        (-53.139, 6.12, 1.51728),
        (-65.777, 12.0, None),
        (-266.218, 2.0, 1.88299),
        (50.677, 2.0, None),
        (52.668, 10.6, 1.51728),  # 35
        (-65.399, 0.2, None),
        (472.769, 2.0, 1.80099),
        (48.457, 12.0, 1.51728),
        (-52.343, 0.2, None),
        (51.708, 2.0, 1.80517),  # 40
        (42.412, 9.4, 1.51728),
        (-112.857, 0.0, None),
        (0.0, 33.0, 1.58267),
        (0.0, 13.2, 1.51633),
        (0.0, d45, None),  # 45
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
