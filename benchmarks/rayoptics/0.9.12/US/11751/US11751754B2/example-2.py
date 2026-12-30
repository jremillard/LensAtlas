"""Endoscope objective, 11 elements, 0.93 to 1.05 mm, f/3.998 to 4.454. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.047  # no value depends on it

POSITIONS = {  # d10, d14
    1: (1.53814, 0.184),
    2: (0.2235, 1.49864),
}


def rows(d10, d14):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.3067, 1.883),  # 1
        (1.2846, 0.4908, None),
        (0.0, 0.3067, 1.883),
        (2.8066, 0.7535, None),
        (-6.0044, 0.2461, 1.883),  # 5
        (2.0069, 0.829, 1.80518),
        (-3.0353, 1.25, None),
        (-7.3199, 0.5043, 1.48749),
        (-1.9686, 0.2805, 1.755),
        (-2.3069, d10, None),  # 10
        (2.5702, 0.4382, 1.48749),
        (-3.62, 0.2805, 1.74077),
        (0.0, 0.0222, None),
        (0.0, d14, None),
        (3.7407, 0.2805, 1.883),  # 15
        (1.6285, 0.2, None),
        (2.2311, 0.9938, 1.51742),
        (-1.8819, 0.2805, 1.95906),
        (-2.327, 0.7326, None),
        (0.0, 5.2147, 1.63854),  # 20
        (0.0, 0.0, None),  # 21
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
print(json.dumps(out))
