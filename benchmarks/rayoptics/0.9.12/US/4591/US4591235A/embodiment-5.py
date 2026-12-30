"""Zoom lens, 13 elements, 28.8 to 82.5 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14, d17, d23
    1: (30.69, 3.9, 20.79, 41.28903),
    2: (10.42, 12.29, 12.4, 49.678838),
    3: (0.8, 23.19, 1.5, 60.569539),
}


def rows(d8, d14, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (206.742, 1.7, 1.7725),  # 1
        (34.144, 7.5, None),
        (-2634.98, 5.4, 1.80741),
        (-59.791, 0.12, None),
        (-130.332, 1.6, 1.7725),  # 5
        (32.411, 1.8, None),
        (29.257, 3.0, 1.84666),
        (38.534, d8, None),
        (34.366, 1.1, 1.834),
        (17.178, 9.0, 1.6968),  # 10
        (-36.473, 1.1, 1.75),
        (-80.97, 0.12, None),
        (30.964, 2.6, 1.618),
        (83.804, d14, None),
        (-87.5, 2.2, 1.80518),  # 15
        (-25.041, 1.0, 1.7495),
        (37.609, d17, None),
        (126.975, 4.8, 1.61762),
        (-32.31, 0.12, None),
        (131.99, 3.2, 1.58913),  # 20
        (-68.06, 2.35, None),
        (-28.435, 1.4, 1.80518),
        (-103.243, d23, None),  # 23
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
