"""Zoom lens, 15 elements, 28.9 to 101.58 mm, f/3.57 to 4.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d7, d13, d19, d22, d28
    1: (0.5, 6.87, 14.94, 2.58, 7.7, 42.285946),
    2: (11.27, 7.74, 8.77, 6.69, 3.59, 49.4787),
    3: (24.99, 10.17, 2.29, 10.13, 0.15, 56.880185),
}


def rows(d5, d7, d13, d19, d22, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (102.026, 2.0, 1.846659),  # 1
        (51.893, 6.04, 1.696797),
        (424.3, 0.12, None),
        (44.599, 4.78, 1.696797),
        (129.757, d5, None),  # 5
        (66.293, 1.2, 1.712995),
        (15.769, d7, None),
        (-66.529, 1.1, 1.882997),
        (24.176, 1.13, None),
        (24.357, 3.26, 1.846658),  # 10
        (-53.985, 0.35, None),
        (-38.85, 1.1, 1.834),
        (112.86, d13, None),
        (0.0, 0.0, None),
        (24.496, 1.2, 1.846659),  # 15
        (13.997, 5.42, 1.603112),
        (-66.163, 0.12, None),
        (28.916, 1.86, 1.772499),
        (61.152, d19, None),
        (-39.67, 2.92, 1.755199),  # 20
        (-12.463, 1.1, 1.804),
        (-564.896, d22, None),
        (206.93, 5.62, 1.48749),
        (-18.031, 0.12, None),
        (86.97, 2.65, 1.696797),  # 25
        (-67.777, 2.81, None),
        (-18.1, 1.4, 1.846659),
        (-49.826, d28, None),  # 28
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
