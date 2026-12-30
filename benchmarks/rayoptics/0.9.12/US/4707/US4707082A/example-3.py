"""Zoom copying lens, 135.3 mm F/8, magnification 0.64 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d12, d14
    1: (6.861, 7.623, 191.5),
    2: (3.0, 3.333, 255.226),
    3: (12.469, 13.853, 334.0),
}


def rows(d2, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-70.16, 3.0, 1.51633),  # 1
        (-168.593, d2, None),
        (26.79, 4.42, 1.57135),
        (43.621, 2.24, None),
        (113.0, 1.2, 1.60342),  # 5
        (26.47, 2.98, None),
        (45.985, 3.52, 1.72),
        (-45.985, 2.98, None),
        (-26.47, 1.2, 1.60342),
        (-113.0, 2.24, None),  # 10
        (-43.621, 4.42, 1.57135),
        (-26.79, d12, None),
        (168.593, 3.0, 1.51633),
        (70.16, d14, None),  # 14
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
