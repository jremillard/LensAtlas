"""Video lens, 11 elements, 1 to 5.7 mm, f/2 to 2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d21
    1: (0.15, 1.87, 0.93, 0.5695903),
    2: (1.32, 0.7, 0.44, 1.059184),
    3: (1.83, 0.19, 0.93, 0.5653731),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (9.4878, 0.1476, 1.80518),  # 1
        (2.8084, 0.6066, 1.60311),
        (-12.8907, 0.0328, None),
        (2.3121, 0.3607, 1.804),
        (6.649, d5, None),  # 5
        (8.1795, 0.082, 1.883),
        (0.749, 0.3607, None),
        (-1.1372, 0.082, 1.51742),
        (1.1372, 0.2623, 1.80518),
        (-9.0495, d10, None),  # 10
        (0.0, 0.16, None),
        (2.1396, 0.3771, 1.60311),
        (-4.1992, d13, None),
        (12.8171, 0.0984, 1.84666),
        (1.8253, 0.0328, None),  # 15
        (2.206, 0.3935, 1.51633),
        (-1.9023, 0.0328, None),
        (3.3465, 0.2951, 1.48749),
        (-163.9585, 0.8198, None),
        (0.0, 0.9182, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
