"""Macro lens for a television camera, 9 elements, 75 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d18
    1: (1e10, 3.749, -0.01888216),
    2: (227.77, 33.898, -0.01752841),
}


def rows(d10, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (38.935, 7.8, 1.692),  # 1
        (187.031, 0.2, None),
        (34.32, 7.8, 1.6228),
        (100.001, 2.6, 1.6134),
        (17.641, 22.8, None),  # 5
        (-17.775, 2.6, 1.60342),
        (-620.324, 8.0, 1.56907),
        (-22.042, 0.2, None),
        (268.749, 8.0, 1.6968),
        (-61.535, d10, None),  # 10
        (-42.82, 3.0, 1.6134),
        (36.328, 9.78, None),
        (450.496, 2.29, 1.617),
        (-89.385, 0.0, None),
        (104.389, 5.98, 1.617),  # 15
        (-40.049, 11.42, None),
        (0.0, 55.5, 1.51633),
        (0.0, d18, None),  # 18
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m"] = magnification(lens)
print(json.dumps(out))
