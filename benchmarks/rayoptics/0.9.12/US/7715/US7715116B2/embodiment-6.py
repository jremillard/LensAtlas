"""Telephoto lens, 8 elements, 292.2 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d12, d14
    1: (7.5, 56.45, 54.935916),
    2: (8.36, 55.59, 54.935906),
    3: (18.75, 45.2, 54.907012),
}


def rows(d9, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (144.256, 8.28, 1.48749),  # 1
        (7306.498, 0.5, None),
        (89.289, 12.15, 1.43875),
        (-340.63, 2.29, None),
        (-369.528, 5.0, 1.79952),  # 5
        (345.506, 59.22, None),
        (44.144, 2.3, 1.79952),
        (28.6, 8.72, 1.497),
        (769.111, d9, None),
        (208.986, 5.92, 1.80518),  # 10
        (-71.396, 2.0, 1.744),
        (31.785, d12, None),
        (-42.448, 3.5, 1.68893),
        (-37.013, d14, None),  # 14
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
print(json.dumps(out))
