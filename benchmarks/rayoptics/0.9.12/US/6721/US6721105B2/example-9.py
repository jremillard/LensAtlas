"""Zoom lens, 14 elements, 9.17 to 69.07 mm, f/2.9 to 4.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d12, d19, d22, d29
    1: (1.6978, 27.1095, 6.2411, 2.3722, 1.032171),
    2: (17.4661, 11.226, 1.3151, 17.376, 1.032145),
    3: (30.9448, 2.572, 1.4085, 24.4561, 1.032028),
}


def rows(d5, d12, d19, d22, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (112.4351, 1.3, 1.84666),  # 1
        (46.604, 4.1, 1.788),
        (-1133.2893, 0.1, None),
        (33.8557, 3.15, 1.49782),
        (95.7487, d5, None),  # 5
        (108.3076, 1.2, 1.804),
        (10.0068, 4.3, None),
        (-29.0221, 0.9, 1.72916),
        (21.5697, 1.7, 1.84666),
        (36.0418, 0.7, None),  # 10
        (22.213, 2.1, 1.84666),
        (133.939, d12, None),
        (0.0, 0.5, None),
        (19.0286, 3.05, 1.49782),
        (-26.3022, 0.2, None),  # 15
        (14.4696, 4.9, 1.757),
        (43.2842, 0.75, None),
        (-27.1397, 0.9, 1.68893),
        (15.2385, d19, None),
        (28.7363, 0.9, 1.83481),  # 20
        (10.1303, 3.85, 1.51823),
        (-21.2189, d22, None),
        (27.6733, 3.0, 1.804),
        (-78.346, 1.0, 1.84666),
        (103.6796, 5.564, None),  # 25
        (0.0, 2.76, 1.51633),
        (0.0, 2.47, None),
        (0.0, 0.5, 1.51633),
        (0.0, d29, None),  # 29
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
