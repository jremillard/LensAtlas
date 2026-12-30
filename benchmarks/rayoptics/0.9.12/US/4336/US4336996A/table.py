"""Zoom lens for optical printers and caption stands, magnification 0.25 to 1, sixteen elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d7, d13, d22
    1: (398.55, 2.361, 90.266, 3.845),
    2: (355.05, 45.861, 46.766, 47.345),
    3: (311.55, 89.361, 3.266, 90.845),
}


def rows(d7, d13, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (0.0, 3.0, 1.6965),  # 1
        (103.0, 6.0, 1.697),
        (-202.4481, 0.1, None),
        (109.0, 5.5, 1.697),
        (-184.0, 0.05, None),  # 5
        (-175.8, 3.0, 1.6965),
        (264.6, d7, None),
        (-102.27, 2.0, 1.4645),
        (83.83, 3.5, 1.74),
        (163.92, 1.5, None),  # 10
        (-200.32, 2.0, 1.4645),
        (59.82, 3.5, 1.74),
        (91.8607, d13, None),
        (1991.4, 3.0, 1.613099),
        (200.0, 6.0, 1.60875),  # 15
        (-185.8, 0.1, None),
        (-212.8, 5.0, 1.60875),
        (-91.9756, 0.1, None),
        (0.0, 6.0, 1.60875),
        (-65.0, 3.0, 1.613099),  # 20
        (65.0, 6.0, 1.60875),
        (0.0, d22, None),
        (93.22, 7.0, 1.6035),
        (-135.83, 0.5, None),
        (-114.63, 3.0, 1.613099),  # 25
        (242.8, 141.53, None),  # 26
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
