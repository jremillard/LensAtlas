"""Magnifying endoscope objective, 9 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d5, d7, d10, d14, d17
    1: (10.9302, 0.8079, 0.1911, 0.6345, 0.5763, 0.6879),
    2: (3.2103, 0.2405, 1.1258, 0.2672, 0.5763, 0.6879),
    3: (1.758, 0.2405, 1.1258, 0.2672, 0.1758, 1.0884),
}


def rows(d5, d7, d10, d14, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.3057, 1.883),  # 1
        (0.8064, 0.7644, None),
        (-9.8211, 0.2675, 1.834),
        (1.2184, 0.9019, 1.48749),
        (-1.453, d5, None),  # 5
        (2.8778, 0.6497, 1.57135),
        (-1.9766, d7, None),
        (0.0, 0.2293, 1.883),
        (1.5249, 0.0413, None),
        (0.0, d10, None),  # 10
        (1.5249, 0.5733, 1.58144),
        (-9.4252, 0.0764, None),
        (1.7037, 0.3057, 1.83481),
        (1.0563, d14, None),
        (1.2184, 1.093, 1.48749),  # 15
        (-1.0563, 0.2675, 1.84666),
        (-4.8651, d17, None),
        (0.0, 2.1402, 1.5592),
        (0.0, 0.0382, None),
        (0.0, 0.2293, 1.51633),  # 20
        (0.0, 0.0, None),  # 21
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
