"""Zoom lens, 16 elements, 36.7 to 349.1 mm, f/4 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d14, d22, d25, d31
    1: (1.65, 64.29, 7.7, 7.67, 50.85, 54.92388),
    2: (54.33, 9.19, 30.12, 32.1, 32.63, 54.93027),
    3: (81.65, 1.73, 4.98, 69.62, 22.18, 54.93654),
}


def rows(d5, d13, d14, d22, d25, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (115.7, 4.05, 1.80518),  # 1
        (86.0, 13.0, 1.497),
        (-1381.92, 0.1, None),
        (81.46, 7.5, 1.497),
        (147.57, d5, None),  # 5
        (244.2, 2.3, 1.883),
        (35.02, 8.5, None),
        (-81.71, 1.8, 1.883),
        (70.69, 2.0, None),
        (62.94, 8.0, 1.84666),  # 10
        (-45.92, 1.7, None),
        (-39.35, 1.7, 1.883),
        (-1962.06, d13, None),
        (0.0, d14, None),
        (460.89, 4.5, 1.48749),  # 15
        (-77.79, 0.1, None),
        (52.92, 4.0, 1.48749),
        (308.92, 0.2, None),
        (61.67, 2.0, 1.84666),
        (35.97, 3.0, None),  # 20
        (42.64, 6.0, 1.48749),
        (-184.28, d22, None),
        (-175.69, 4.0, 1.76182),
        (-55.0, 2.0, 1.83481),
        (314.96, d25, None),  # 25
        (-238.47, 7.0, 1.51633),
        (-39.0, 0.1, None),
        (166.93, 5.0, 1.51118),
        (-138.51, 3.99, None),
        (-38.85, 2.0, 1.801),  # 30
        (-89.67, d31, None),  # 31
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
