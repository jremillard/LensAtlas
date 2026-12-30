"""Zoom lens, 11 elements, 36 to 83 mm, f/2.8 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d21
    1: (0.98, 27.77, 46.404352),
    2: (13.236, 15.077, 52.331066),
    3: (19.746, 2.376, 62.582102),
}


def rows(d5, d11, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (3092.123, 1.6, 1.84666),  # 1
        (104.769, 4.33, 1.816),
        (-570.048, 0.16, None),
        (65.977, 4.49, 1.6516),
        (2158.113, d5, None),  # 5
        (11866.281, 1.45, 1.883),
        (21.855, 9.06, None),
        (-45.651, 1.19, 1.618),
        (185.6, 0.1, None),
        (48.905, 3.4, 1.80518),  # 10
        (-168.19, d11, None),
        (125.99, 2.28, 1.804),
        (-138.952, 0.28, None),
        (38.738, 2.97, 1.804),
        (118.93, 0.1, None),  # 15
        (26.088, 3.11, 1.53172),
        (68.374, 2.57, None),
        (-281.1, 9.66, 1.84666),
        (21.464, 1.89, None),
        (85.12, 4.7, 1.48749),  # 20
        (-26.537, d21, None),  # 21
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
