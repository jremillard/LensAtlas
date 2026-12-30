"""Zoom lens, 17 elements, 137 to 588 mm, f/6.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d14, d22, d30
    1: (3.07, 159.89, 3.55, 135.75364),
    2: (110.94, 40.57, 15.01, 136.820016),
    3: (159.79, 1.69, 5.03, 136.429612),
}


def rows(d7, d14, d22, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (380.579, 10.0, 1.51728),  # 1
        (-380.579, 0.13, None),
        (210.0, 9.7, 1.497),
        (-370.0, 1.47, None),
        (-360.0, 5.21, 1.7725),  # 5
        (191.355, 7.28, 1.48749),
        (0.0, d7, None),
        (384.822, 2.9, 1.497),
        (108.664, 6.37, None),
        (-170.124, 2.8, 1.618),  # 10
        (2037.3, 2.87, None),
        (-131.719, 2.89, 1.71736),
        (-57.789, 2.79, 1.618),
        (-624.975, d14, None),
        (0.0, 4.7, 1.618),  # 15
        (-115.17, 0.1, None),
        (144.78, 7.02, 1.67),
        (-85.0, 2.8, 1.74077),
        (-712.969, 0.1, None),
        (76.282, 4.79, 1.618),  # 20
        (448.0, 2.68, 1.60342),
        (93.0, d22, None),
        (-241.0, 3.51, 1.7725),
        (82.4, 0.1, None),
        (58.481, 3.48, 1.68893),  # 25
        (149.326, 62.64, None),
        (41.848, 2.71, 1.59951),
        (83.914, 0.1, None),
        (54.3, 1.91, 1.804),
        (32.583, d30, None),  # 30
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
