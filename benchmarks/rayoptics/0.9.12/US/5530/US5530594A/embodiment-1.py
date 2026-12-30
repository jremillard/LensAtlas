"""Zoom lens, 13 elements, 70.599 to 202.444 mm, f/4.09 to 5.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d23
    1: (4.5707, 16.1257, 41.765843),
    2: (28.4524, 7.7669, 51.925418),
    3: (35.0774, 1.6901, 69.395369),
}


def rows(d5, d10, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (90.2192, 1.875, 1.86074),  # 1
        (56.4067, 5.625, 1.5168),
        (-3207.935, 0.125, None),
        (108.5369, 4.0, 1.50137),
        (-302.2972, d5, None),  # 5
        (-82.6007, 1.375, 1.6516),
        (19.9831, 3.75, 1.86074),
        (37.1254, 3.625, None),
        (-42.4576, 1.375, 1.77279),
        (3344.211, d10, None),  # 10
        (379.7595, 4.0, 1.51823),
        (-37.9647, 0.125, None),
        (153.5445, 4.625, 1.51823),
        (-36.1209, 1.375, 1.79631),
        (-105.0394, 0.375, None),  # 15
        (23.1575, 7.25, 1.5168),
        (-65.776, 1.375, 1.80458),
        (168.9502, 2.75, None),
        (0.0, 28.918, None),
        (-15.1836, 1.5, 1.80411),  # 20
        (-28.2829, 0.125, None),
        (-278.6342, 3.375, 1.78472),
        (-47.8903, d23, None),  # 23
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
