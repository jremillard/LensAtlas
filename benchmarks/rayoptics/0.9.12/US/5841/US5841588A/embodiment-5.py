"""Zoom lens, 15 elements, 71.4 to 292 mm, f/4.18 to 5.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d13, d22, d26
    1: (2.8617, 2.48092, 51.18721, 25.43404, 42.3003),
    2: (29.88992, 12.38252, 20.27195, 19.41949, 66.0076),
    3: (67.94453, 6.88488, 5.42781, 1.70665, 94.11647),
}


def rows(d5, d9, d13, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (214.029, 2.2, 1.8061),  # 1
        (90.2555, 6.8, 1.49782),
        (-498.1887, 0.4, None),
        (89.3973, 5.8, 1.5168),
        (-11932.368, d5, None),  # 5
        (-145.6476, 1.7, 1.796681),
        (43.5093, 2.0, None),
        (34.864, 4.6, 1.648311),
        (351.0881, d9, None),
        (-64.4069, 1.5, 1.79631),  # 10
        (49.7607, 1.6, None),
        (64.4924, 4.3, 1.69911),
        (-109.716, d13, None),
        (-225.3807, 2.0, 1.79631),
        (123.3469, 3.6, 1.51823),  # 15
        (-63.6497, 0.8, None),
        (69.2577, 6.5, 1.64),
        (-33.739, 1.3, 1.80384),
        (-98.7166, 0.8, None),
        (85.6308, 4.0, 1.48749),  # 20
        (-74.7968, 2.0, 1.60342),
        (-235.8495, d22, None),
        (202.1553, 3.0, 1.69911),
        (-73.3733, 3.8, None),
        (-65.4273, 1.5, 1.772789),  # 25
        (34.554, d26, None),  # 26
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
