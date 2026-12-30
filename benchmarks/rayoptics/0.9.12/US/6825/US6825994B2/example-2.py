"""Telephoto lens, 14 elements, 180 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d12, d17, d18, d23, d28
    1: (1e10, 3.18, 19.23, 16.89, 33.24, 67.734328),
    2: (244.461, 20.84, 1.56, 1.5, 48.64, 67.741174),
    3: (246.059, 20.84, 1.56, 1.5, 44.62, 67.734167),
}


def rows(d12, d17, d18, d23, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (279.775, 4.26, 1.48749),  # 1
        (-186.595, 0.2, None),
        (110.269, 7.28, 1.497),
        (-97.507, 2.15, None),
        (-86.393, 2.7, 1.801),  # 5
        (-635.935, 0.2, None),
        (76.257, 4.16, 1.497),
        (231.844, 4.16, None),
        (51.076, 2.9, 1.80518),
        (39.965, 1.32, None),  # 10
        (52.06, 6.1, 1.48749),
        (-185.722, d12, None),
        (-237.871, 1.8, 1.883),
        (37.154, 5.41, None),
        (-74.883, 1.6, 1.48749),  # 15
        (39.723, 5.08, 1.84666),
        (1102.912, d17, None),
        (0.0, d18, None),
        (35.225, 6.5, 1.762),
        (0.0, 0.15, None),  # 20
        (91.321, 6.5, 1.497),
        (-46.982, 2.0, 1.5927),
        (23.402, d23, None),
        (0.0, 11.36, None),
        (-29.524, 3.0, 1.834),  # 25
        (-40.413, 0.15, None),
        (132.537, 6.28, 1.48749),
        (-55.659, d28, None),  # 28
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
