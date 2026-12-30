"""Zoom lens, 7 elements, 8.15 to 23.5 mm, f/2.8 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.41  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (14.36, 8.18, -0.006793),
    2: (6.78, 13.07, -0.022149),
    3: (2.5, 21.0, -0.022538),
}


def rows(d6, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (11.351, 0.8, 1.83481),  # 1
        (6.437, 1.7, None),
        (38.817, 0.8, 1.7725),
        (8.806, 1.26, None),
        (8.481, 1.58, 1.80518),  # 5
        (14.881, d6, None),
        (8.882, 2.11, 1.55963),
        (-62.753, 0.1, None),
        (7.849, 2.9, 1.6779),
        (-7.864, 1.59, 1.834),  # 10
        (5.228, 0.43, None),
        (11.419, 1.81, 1.62012),
        (-25.228, d13, None),
        (0.0, 5.0, 1.51633),
        (0.0, d15, None),  # 15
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
