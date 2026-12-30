"""Camera lens, 11 elements, 8.01 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.4  # no value depends on it

POSITIONS = {  # object distance, d4, d22
    1: (1e10, 2.216, 11.505),
    2: (262.07, 1.975, 11.747),
    3: (107.76, 1.65, 12.071),
}


def rows(d4, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (18.157, 0.73, 1.95),  # 1
        (9.576, 3.97, None),
        (-226.633, 2.82, 2.00069),
        (-36.96, d4, None),
        (733.452, 0.7, 1.804),  # 5
        (9.923, 2.66, None),
        (827.747, 7.5, 2.00069),
        (-7.398, 4.97, 1.84666),
        (-118.569, 0.1, None),
        (14.777, 2.73, 1.51633),  # 10
        (-22.375, 1.49, None),
        (0.0, 3.12, None),
        (0.0, 2.02, None),
        (0.0, 1.51, None),
        (-7.247, 2.76, 1.51742),  # 15
        (31.705, 2.42, 1.618),
        (-11.024, 0.1, None),
        (120.757, 0.7, 2.00069),
        (11.681, 2.72, 1.497),
        (-18.537, 0.1, None),  # 20
        (21.757, 1.74, 1.95375),
        (-418.039, d22, None),
        (0.0, 0.75, 1.51633),
        (0.0, 1.044247, None),  # 24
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
