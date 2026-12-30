"""Telephoto lens, 14 elements, 180 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d12, d17, d18, d23, d28
    1: (1e10, 2.71, 18.99, 17.49, 33.11, 67.705351),
    2: (244.381, 20.06, 1.64, 1.5, 49.11, 67.712236),
    3: (245.164, 20.06, 1.64, 1.5, 46.83, 67.704905),
}


def rows(d12, d17, d18, d23, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (219.806, 4.75, 1.48749),  # 1
        (-167.403, 0.2, None),
        (96.493, 7.61, 1.497),
        (-115.166, 2.15, None),
        (-97.473, 2.7, 1.801),  # 5
        (-2344.029, 0.2, None),
        (77.432, 3.43, 1.497),
        (188.682, 4.6, None),
        (51.519, 2.9, 1.80518),
        (39.733, 1.17, None),  # 10
        (50.039, 6.08, 1.48749),
        (-190.512, d12, None),
        (-230.154, 1.8, 1.883),
        (36.736, 5.18, None),
        (-80.91, 1.6, 1.48749),  # 15
        (38.024, 4.96, 1.84666),
        (460.489, d17, None),
        (0.0, d18, None),
        (34.71, 6.5, 1.762),
        (0.0, 0.15, None),  # 20
        (98.551, 6.5, 1.497),
        (-46.38, 2.0, 1.5927),
        (23.152, d23, None),
        (0.0, 11.36, None),
        (-29.447, 3.0, 1.834),  # 25
        (-39.203, 0.15, None),
        (120.767, 6.5, 1.48749),
        (-58.015, d28, None),  # 28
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
