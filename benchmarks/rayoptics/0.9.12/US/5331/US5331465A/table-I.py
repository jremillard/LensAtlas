"""Macro lens for a television camera, 9 elements, 75 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d19
    1: (1e10, 3.302, 0.07111043),
    2: (229.12, 33.35, 0.1022668),
}


def rows(d10, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (36.489, 7.8, 1.692),  # 1
        (125.98, 0.2, None),
        (31.708, 7.8, 1.6223),
        (-718.251, 2.6, 1.6134),
        (17.187, 22.8, None),  # 5
        (-17.887, 2.6, 1.60342),
        (-174.54, 8.0, 1.56907),
        (-22.556, 0.2, None),
        (118.921, 8.0, 1.56907),
        (-60.202, d10, None),  # 10
        (-73.592, 3.0, 1.6134),
        (34.094, 9.75, None),
        (0.0, 2.4, 1.6228),
        (-133.779, 1.41, None),
        (55.049, 5.22, 1.6228),  # 15
        (-55.049, 10.74, None),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, d19, None),  # 19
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
