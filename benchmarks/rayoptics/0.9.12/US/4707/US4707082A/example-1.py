"""Zoom copying lens, 135.4 mm F/8, magnification 0.64 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d12, d14
    1: (6.301, 6.297, 195.3),
    2: (3.333, 3.0, 258.134),
    3: (10.6, 11.074, 339.5),
}


def rows(d2, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-64.416, 3.0, 1.62299),  # 1
        (-138.849, d2, None),
        (22.71, 3.861, 1.62299),
        (34.29, 0.727, None),
        (71.747, 1.2, 1.60342),  # 5
        (22.266, 3.009, None),
        (41.545, 3.991, 1.67003),
        (-41.545, 3.009, None),
        (-22.266, 1.2, 1.60342),
        (-71.747, 0.727, None),  # 10
        (-34.29, 3.861, 1.62299),
        (-22.71, d12, None),
        (138.849, 3.0, 1.62299),
        (64.416, d14, None),  # 14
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_1"] = None  # this program cannot calculate it
out["total"] = None  # this program cannot calculate it
out["bf_2"] = None  # this program cannot calculate it
out["bf_3"] = None  # this program cannot calculate it
print(json.dumps(out))
