"""Zoom lens, 19 elements, 36 to 342.49 mm, f/3.4 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d22, d29, d34
    1: (2.08, 37.04, 3.36, 19.32, 15.35, 41.0324),
    2: (48.12, 14.23, 14.82, 7.29, 19.24, 60.01425),
    3: (72.38, 3.24, 19.83, 1.74, 2.01, 88.44646),
}


def rows(d5, d13, d19, d22, d29, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (150.454, 3.0, 1.834),  # 1
        (76.161, 9.0, 1.497),
        (-535.0, 0.2, None),
        (73.208, 6.8, 1.497),
        (688.044, d5, None),  # 5
        (4487.277, 1.9, 1.83481),
        (29.607, 6.4, None),
        (-79.843, 1.5, 1.804),
        (92.957, 1.0, None),
        (51.272, 5.5, 1.84666),  # 10
        (-53.214, 0.8, None),
        (-50.955, 1.5, 1.804),
        (93.576, d13, None),
        (0.0, 1.0, None),
        (76.26, 3.3, 1.60311),  # 15
        (-77.588, 0.2, None),
        (37.128, 5.2, 1.48749),
        (-63.248, 1.5, 1.84666),
        (260.156, d19, None),
        (-46.686, 1.5, 1.70154),  # 20
        (36.228, 3.8, 1.84666),
        (375.421, d22, None),
        (-93.888, 3.6, 1.5725),
        (-34.97, 0.2, None),
        (132.184, 3.5, 1.56384),  # 25
        (-87.468, 0.2, None),
        (47.029, 7.0, 1.497),
        (-33.76, 1.8, 1.834),
        (1534.687, d29, None),
        (319.747, 1.5, 1.804),  # 30
        (47.717, 2.0, None),
        (311.32, 1.5, 1.7725),
        (85.055, 3.0, 1.78472),
        (0.0, d34, None),  # 34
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
