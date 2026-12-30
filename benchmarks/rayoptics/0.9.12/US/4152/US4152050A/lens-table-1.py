"""Camera lens, 11 elements, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (194.884, 28.562, 1.618),  # 1
    (383.204, 0.408, None),
    (122.152, 6.121, 1.79952),
    (66.095, 36.968, None),
    (188.309, 4.896, 1.79952),  # 5
    (80.086, 19.504, None),
    (3344.88, 12.241, 1.744),
    (-537.227, 0.408, None),
    (97.621, 4.896, 1.6516),
    (52.645, 21.177, None),  # 10
    (129.087, 4.08, 1.734),
    (54.046, 53.738, 1.64769),
    (-88.815, 7.589, None),
    (-210.541, 42.925, 1.717),
    (-59.557, 0.404, None),  # 15
    (-59.253, 6.12, 1.80518),
    (283.197, 7.222, None),
    (-195.391, 12.241, 1.589),
    (-72.395, 0.408, None),
    (2662.984, 14.281, 1.58913),  # 20
    (-154.893, 197.503046, None),  # 21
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
