"""Endoscope zoom objective, 8 elements, 1 to 1.24 mm, f/8 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d5, d11
    1: (12.0, 0.834, 0.557),
    2: (2.47, 0.39, 1.001),
}


def rows(d5, d11):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.357, 1.883),  # 1
        (1.188, 0.509, None),
        (7.048, 0.357, 1.72916),
        (0.785, 0.357, 1.84666),
        (3.039, d5, None),  # 5
        (0.0, 0.072, None),
        (1.892, 0.447, 1.883),
        (28.548, 0.271, None),
        (13.741, 0.267, 1.92286),
        (1.075, 0.536, 1.816),  # 10
        (-1.424, d11, None),
        (-0.866, 0.267, 1.816),
        (-2.251, 0.045, None),
        (-17.329, 0.442, 1.84666),
        (-1.982, 0.558, None),  # 15
        (0.0, 0.745, 1.51407),
        (0.0, 0.267, 1.51),
        (0.0, 0.07, None),  # 18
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
