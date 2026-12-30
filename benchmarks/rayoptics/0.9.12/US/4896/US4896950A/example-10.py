"""Zoom lens, 19 elements, 35.9 to 342 mm, f/4 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d25, d28, d35
    1: (1.55, 50.9, 16.07, 33.1, 58.83205),
    2: (42.29, 31.12, 62.55, 17.33, 58.84852),
    3: (69.45, 8.61, 93.53, 16.14, 58.8847),
}


def rows(d5, d14, d25, d28, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (160.99, 4.0, 1.72047),  # 1
        (80.56, 14.0, 1.497),
        (-260.59, 0.1, None),
        (71.56, 8.0, 1.497),
        (194.54, d5, None),  # 5
        (252.91, 2.0, 1.883),
        (26.85, 8.0, None),
        (-80.59, 2.7, 1.84666),
        (-79.79, 1.5, 1.883),
        (89.22, 1.2, None),  # 10
        (48.92, 7.0, 1.84666),
        (-48.92, 1.4, None),
        (-38.47, 1.5, 1.883),
        (463.58, d14, None),
        (0.0, 0.0, None),  # 15
        (249.41, 4.5, 1.51742),
        (-96.66, 0.1, None),
        (108.95, 4.5, 1.56384),
        (-785.46, 0.1, None),
        (40.14, 4.5, 1.53256),  # 20
        (1015.87, 1.0, None),
        (-311.47, 4.8, 1.80518),
        (43.87, 3.8, None),
        (112.87, 4.5, 1.53256),
        (-75.22, d25, None),  # 25
        (-76.49, 4.2, 1.80518),
        (-53.27, 2.0, 1.883),
        (-963.97, d28, None),
        (185.18, 9.0, 1.618),
        (-60.46, 0.1, None),  # 30
        (77.23, 7.0, 1.51118),
        (-1126.73, 10.0, None),
        (-57.61, 2.0, 1.801),
        (518.66, 5.0, 1.51633),
        (-108.6, d35, None),  # 35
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
