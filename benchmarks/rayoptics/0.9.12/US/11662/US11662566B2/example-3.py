"""Endoscope objective that focuses from far to near by moving lenses, 9 elements, 1.113 mm, f/9.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.056  # no value depends on it

POSITIONS = {  # object distance, d7, d9, d10, d13
    1: (10.4, 1.06, 0.19, 0.17, 1.44),
    2: (1.24, 0.15, 1.1, 1.25, 0.37),
}


def rows(d7, d9, d10, d13):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.35, 1.88299),  # 1
        (1.5057, 0.6165, None),
        (0.0, 0.35, 2.001),
        (0.0, 0.6604, None),
        (-2.4474, 0.4, 1.88299),  # 5
        (1.3641, 0.9738, 1.497),
        (-1.423, d7, None),
        (2.5845, 0.6853, 1.497),
        (-2.3861, d9, None),
        (0.0, d10, None),  # 10
        (-15.5744, 0.6185, 1.92286),
        (-1.4252, 0.36, 1.91082),
        (2.3841, d13, None),
        (2.6161, 0.966, 1.43875),
        (-3.1116, 0.1291, None),  # 15
        (4.8811, 1.3804, 1.43875),
        (-1.6182, 0.35, 1.92286),
        (-3.7717, 1.282, None),
        (0.0, 3.2, 1.88299),
        (0.0, 0.4, 1.47144),  # 20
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
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
