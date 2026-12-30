"""Zoom lens, 16 elements, 28.9 to 129.62 mm, f/3.63 to 5.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d15, d21, d24, d30
    1: (0.5, 1.28, 16.62, 1.97, 7.74, 37.9349),
    2: (14.24, 2.46, 9.04, 7.12, 2.59, 45.32759),
    3: (28.14, 6.6, 1.77, 9.48, 0.23, 48.53704),
}


def rows(d5, d9, d15, d21, d24, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (99.438, 2.0, 1.846659),  # 1
        (53.376, 8.81, 1.696797),
        (416.468, 0.12, None),
        (42.711, 6.58, 1.696797),
        (104.659, d5, None),  # 5
        (61.437, 1.2, 1.804),
        (18.345, 5.45, None),
        (-164.382, 1.5, 1.698947),
        (-63.504, d9, None),
        (-52.701, 1.1, 1.882997),  # 10
        (19.537, 1.31, None),
        (21.028, 3.35, 1.846658),
        (-126.059, 0.61, None),
        (-45.272, 1.1, 1.806098),
        (113.769, d15, None),  # 15
        (0.0, 0.0, None),
        (25.691, 1.2, 1.846659),
        (13.45, 4.76, 1.603112),
        (-70.911, 0.12, None),
        (26.195, 1.77, 1.772499),  # 20
        (63.034, d21, None),
        (-52.944, 3.08, 1.755199),
        (-12.463, 1.1, 1.804),
        (579.525, d24, None),
        (132.613, 4.95, 1.48749),  # 25
        (-18.301, 0.12, None),
        (79.081, 2.45, 1.696797),
        (-73.176, 3.7, None),
        (-17.191, 1.4, 1.846659),
        (-62.994, d30, None),  # 30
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
