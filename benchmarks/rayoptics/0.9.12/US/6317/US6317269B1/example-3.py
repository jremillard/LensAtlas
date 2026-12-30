"""Projection lens, 14 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (3.7761, 0.6564, 1.7432),  # 1
    (10.8807, 0.2034, None),
    (2.4948, 0.1627, 1.6204),
    (1.5099, 0.3157, None),
    (2.8442, 0.122, 1.7859),  # 5
    (1.3871, 0.5568, None),
    (-3.2376, 0.1017, 1.8467),
    (3.2253, 0.9936, None),
    (-8.7215, 0.3552, 1.5163),
    (-2.0911, 1.8569, None),  # 10
    (3.401, 0.0936, 1.762),
    (2.0452, 0.1627, 1.8052),
    (38.1392, 1.0055, None),
    (2.7193, 0.3999, 1.8052),
    (-1.024, 0.0936, 1.7552),  # 15
    (1.7858, 0.1986, None),
    (-9.3394, 0.3382, 1.4875),
    (-0.8469, 0.0936, 1.8467),
    (-2.0888, 0.6869, None),
    (-9.1991, 0.2848, 1.713),  # 20
    (-1.918, 0.0122, None),
    (3.6012, 0.4882, 1.6485),
    (-1.8634, 0.1017, 1.8467),
    (-9.5915, 0.6775, None),
    (0.0, 1.7412, 1.5163),  # 25
    (0.0, -6.4e-05, None),  # 26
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
