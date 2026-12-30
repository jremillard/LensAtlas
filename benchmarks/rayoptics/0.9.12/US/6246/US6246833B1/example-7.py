"""Camera lens, 11 elements, 100 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d11, d12, d18
    1: (1e10, 2.991, 21.473, 26.651, 11.902),
    2: (257.77, 13.545, 10.92, 14.791, 23.763),
    3: (162.95, 22.894, 1.571, 4.774, 33.78),
}


def rows(d6, d11, d12, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (122.257, 3.34, 1.60311),  # 1
        (-176.527, 0.1, None),
        (47.907, 1.52, 1.80518),
        (25.369, 0.86, None),
        (26.095, 6.44, 1.6779),  # 5
        (1030.958, d6, None),
        (-179.096, 1.2, 1.81554),
        (44.569, 2.33, None),
        (-4713.562, 1.2, 1.62041),
        (34.35, 3.3, 1.84666),  # 10
        (129.691, d11, None),
        (0.0, d12, None),
        (-151.066, 3.0, 1.744),
        (-49.607, 0.1, None),
        (34.756, 7.2, 1.744),  # 15
        (-49.328, 0.1, None),
        (-47.984, 1.2, 1.6727),
        (27.217, d18, None),
        (-34.203, 1.2, 1.883),
        (-64.514, 0.15, None),  # 20
        (132.41, 6.26, 1.803),
        (-118.235, 57.250837, None),  # 22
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
