"""Zoom lens, 20 elements, 1 to 12.6 mm, f/1.85 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 18
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d14, d17, d38
    1: (0.07, 4.85, 0.21, 0.5872),
    2: (3.1, 1.39, 0.64, 0.585128),
    3: (4.81, 0.16, 0.15, 0.590399),
}


def rows(d7, d14, d17, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (56.973, 0.23, 1.76168),  # 1
        (8.329, 1.2, 1.49845),
        (-73.454, 0.68, None),
        (10.984, 0.96, 1.62032),
        (-35.892, 0.02, None),  # 5
        (5.815, 0.65, 1.69979),
        (12.668, d7, None),
        (10.568, 0.11, 1.88814),
        (2.047, 0.39, None),
        (12.973, 0.08, 1.80811),  # 10
        (4.987, 0.46, None),
        (-1.98, 0.08, 1.77621),
        (4.859, 0.34, 1.93306),
        (-5.305, d14, None),
        (-2.759, 0.09, 1.77621),  # 15
        (3.082, 0.36, 1.81265),
        (-82.751, d17, None),
        (0.0, 0.24, None),
        (23.259, 0.36, 1.72793),
        (-4.749, 0.02, None),  # 20
        (6.47, 0.36, 1.62032),
        (-11.349, 0.02, None),
        (4.663, 0.61, 1.48915),
        (-3.565, 0.17, 1.83932),
        (12.185, 1.58, None),  # 25
        (-112.08, 0.36, 1.50349),
        (-4.73, 0.02, None),
        (21.834, 0.15, 1.83932),
        (1.785, 0.77, 1.50349),
        (-8.612, 0.02, None),  # 30
        (5.602, 0.84, 1.51825),
        (-2.021, 0.15, 1.80811),
        (-107.805, 0.03, None),
        (7.611, 0.79, 1.50349),
        (-2.495, 0.53, None),  # 35
        (0.0, 3.16, 1.60718),
        (0.0, 1.71, 1.51825),
        (0.0, d38, None),  # 38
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
