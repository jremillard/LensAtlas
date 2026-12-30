"""Zoom lens, 14 elements, 7.71 to 21.83 mm, f/2 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.39  # no value depends on it

POSITIONS = {  # d8, d14, d25, d33
    1: (36.63, 1.34, 1.77, 2.25113),
    2: (18.44, 9.39, 11.92, 2.243733),
    3: (4.71, 1.2, 33.85, 2.22841),
}


def rows(d8, d14, d25, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (-87.189, 1.85, 1.80518),  # 1
        (-26.718, 0.3, None),
        (-67.919, 0.6, 1.883),
        (10.618, 21.1, None),
        (0.0, 6.1, None),  # 5
        (-24.054, 2.45, 1.834),
        (-13.609, 0.9, 1.48749),
        (-70.444, d8, None),
        (-17.138, 1.4, 1.51742),
        (-20.32, 0.15, None),  # 10
        (-432.818, 3.5, 1.497),
        (-42.602, 0.15, None),
        (157.019, 3.25, 1.497),
        (-91.922, d14, None),
        (18.794, 9.85, 1.497),  # 15
        (-118.328, 0.94, None),
        (131.689, 2.05, 1.497),
        (-652.843, 0.96, None),
        (-65.988, 1.3, 1.7725),
        (161.49, 0.66, None),  # 20
        (66.076, 1.1, 1.834),
        (10.85, 9.2, 1.60311),
        (-23.205, 0.64, None),
        (-17.281, 0.9, 1.8061),
        (-56.048, d25, None),  # 25
        (-79.009, 1.6, 1.48749),
        (-56.828, 3.55, None),
        (0.0, 0.81, 1.55),
        (0.0, 1.6, 1.52),
        (0.0, 0.57, 1.55),  # 30
        (0.0, 20.0, 1.58913),
        (0.0, 0.8, 1.51633),
        (0.0, d33, None),  # 33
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
