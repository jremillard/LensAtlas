"""Zoom lens, 21 elements, 4.14 to 8.29 mm, f/2.1 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.21  # no value depends on it

POSITIONS = {  # d12, d18, d27, d29, d35
    1: (27.64, 2.09, 1.72, 3.18, 2.263433),
    2: (3.14, 9.36, 18.94, 3.18, 2.260786),
}


def rows(d12, d18, d27, d29, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (36.443, 2.46, 1.72515),  # 1
        (199.905, 0.2, None),
        (23.16, 0.7, 1.883),
        (9.561, 4.22, None),
        (390.216, 1.2, 1.7859),  # 5
        (13.449, 32.0, None),
        (0.0, 17.6, 1.51633),
        (0.0, 0.1, None),
        (0.0, 6.2, None),
        (-53.738, 1.81, 1.834),  # 10
        (-18.981, 0.9, 1.48749),
        (74.644, d12, None),
        (-15.815, 1.53, 1.51742),
        (-18.161, 0.2, None),
        (635.021, 2.42, 1.51633),  # 15
        (-62.379, 0.1, None),
        (75.519, 3.28, 1.60311),
        (-218.125, d18, None),
        (26.454, 4.82, 1.497),
        (-1733.325, 1.8, 1.51633),  # 20
        (42.46, 0.57, None),
        (21.703, 4.37, 1.497),
        (-133.805, 2.52, None),
        (63.588, 1.0, 1.834),
        (12.233, 6.25, 1.48749),  # 25
        (-15.689, 0.9, 1.834),
        (-85.141, d27, None),
        (-2658.988, 1.52, 1.48749),
        (-55.29, d29, None),
        (0.0, 0.81, 1.55),  # 30
        (0.0, 1.6, 1.52),
        (0.0, 0.57, 1.55),
        (0.0, 20.0, 1.58913),
        (0.0, 0.8, 1.51633),
        (0.0, d35, None),  # 35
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
