"""Zoom lens, 12 elements, 7.71 to 21.83 mm, f/2 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.39  # no value depends on it

POSITIONS = {  # d8, d14, d23, d31
    1: (39.95, 1.5, 2.78, 2.015404),
    2: (18.87, 12.9, 12.46, 2.011997),
    3: (2.97, 7.29, 33.97, 2.01623),
}


def rows(d8, d14, d23, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (-79.9, 1.86, 1.80518),  # 1
        (-23.431, 0.19, None),
        (-54.19, 0.6, 1.883),
        (10.661, 20.03, None),
        (0.0, 6.69, None),  # 5
        (-15.979, 2.24, 1.834),
        (-11.756, 0.8, 1.48749),
        (-25.517, d8, None),
        (-17.236, 1.4, 1.60342),
        (-20.264, 0.13, None),  # 10
        (-166.704, 3.82, 1.497),
        (-36.269, 0.16, None),
        (149.167, 3.48, 1.497),
        (-95.752, d14, None),
        (20.581, 9.91, 1.497),  # 15
        (-99.859, 2.13, None),
        (-95.956, 1.5, 1.7725),
        (216.409, 2.67, None),
        (73.146, 1.3, 1.834),
        (11.75, 9.2, 1.60311),  # 20
        (-22.614, 0.46, None),
        (-18.667, 1.0, 1.7859),
        (-58.545, d23, None),
        (0.0, 1.6, 1.51633),
        (0.0, 4.0, None),  # 25
        (0.0, 0.81, 1.55),
        (0.0, 1.6, 1.52),
        (0.0, 20.0, 1.58913),
        (0.0, 0.57, 1.55),
        (0.0, 0.8, 1.51633),  # 30
        (0.0, d31, None),  # 31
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
