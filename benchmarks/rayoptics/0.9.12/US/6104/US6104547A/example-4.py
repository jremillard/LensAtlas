"""Zoom lens, 11 elements, 1 to 3.67 mm, f/2.5 to 2.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d22, d24
    1: (0.19, 3.08, 0.65, 0.33, 0.618048),
    2: (1.39, 1.87, 0.45, 0.53, 0.617832),
    3: (2.7, 0.57, 0.2, 0.78, 0.612424),
}


def rows(d5, d11, d14, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (9.314, 0.25, 1.846659),  # 1
        (4.736, 0.79, 1.58913),
        (-79.186, 0.04, None),
        (3.834, 0.49, 1.794997),
        (7.095, d5, None),  # 5
        (9.177, 0.15, 1.834807),
        (1.266, 0.48, None),
        (-28.327, 0.13, 1.788001),
        (1.918, 0.21, None),
        (2.054, 0.4, 1.846659),  # 10
        (11.141, d11, None),
        (0.0, 0.26, None),
        (0.0, 0.19, 1.743198),
        (-7.397, d14, None),
        (2.635, 0.38, 1.725999),  # 15
        (-80.984, 0.04, None),
        (1.536, 0.3, 1.6968),
        (8.646, 0.15, None),
        (-10.837, 0.34, 1.846659),
        (1.186, 0.19, None),  # 20
        (4.069, 0.38, 1.772499),
        (-2.73, d22, None),
        (0.0, 0.94, 1.51633),
        (0.0, d24, None),  # 24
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
