"""Zoom lens, 21 elements, 36.29 to 342.08 mm, f/3.4 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d21, d24, d32, d38
    1: (1.81, 38.38, 2.78, 18.48, 6.36, 56.125319),
    2: (50.04, 12.4, 12.2, 8.35, 10.47, 78.661365),
    3: (76.81, 2.77, 19.1, 2.61, 2.31, 95.233626),
}


def rows(d6, d14, d21, d24, d32, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (174.603, 3.0, 1.834),  # 1
        (84.283, 0.12, None),
        (84.348, 9.3, 1.497),
        (-330.569, 0.15, None),
        (72.746, 7.0, 1.497),  # 5
        (354.096, d6, None),
        (105.889, 1.9, 1.883),
        (30.752, 5.0, None),
        (-374.461, 1.5, 1.804),
        (35.598, 4.1, 1.69895),  # 10
        (-3452.135, 2.6, None),
        (-43.226, 1.6, 1.83481),
        (43.226, 3.9, 1.84666),
        (-179.163, d14, None),
        (0.0, 1.1, None),  # 15
        (178.565, 2.5, 1.6516),
        (-86.703, 0.15, None),
        (44.23, 5.1, 1.51112),
        (-44.23, 0.12, None),
        (-43.131, 1.5, 1.68893),  # 20
        (-1170.951, d21, None),
        (-55.745, 2.0, 1.6516),
        (31.534, 3.6, 1.85026),
        (160.788, d24, None),
        (-385.105, 1.5, 1.84666),  # 25
        (84.584, 5.3, 1.51633),
        (-44.321, 0.15, None),
        (71.035, 4.4, 1.60311),
        (-78.923, 0.15, None),
        (42.674, 6.8, 1.48749),  # 30
        (-42.674, 1.5, 1.83481),
        (-3581.258, d32, None),
        (-367.086, 1.5, 1.83481),
        (38.786, 3.3, None),
        (-157.328, 1.5, 1.8061),  # 35
        (79.222, 0.8, None),
        (59.228, 4.8, 1.69895),
        (-70.13, d38, None),  # 38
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
