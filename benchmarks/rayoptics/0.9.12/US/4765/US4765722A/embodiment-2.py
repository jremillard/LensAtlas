"""Zoom lens, 23 elements, 24 to 275 mm, f/1.8 to 2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d18, d29, d40
    1: (0.56, 121.0, 2.27, 45.08, 15.46585),
    2: (51.4, 60.31, 12.12, 45.08, 15.72595),
    3: (91.05, 9.25, 23.53, 49.55, 11.45905),
    4: (114.36, 7.39, 2.08, 45.08, 15.51576),
}


def rows(d7, d15, d18, d29, d40):
    """Surfaces 1 to 40: radius (0 is flat), thickness, index."""
    return [
        (206.936, 4.5, 1.80454),  # 1
        (118.413, 4.0, None),
        (118.361, 20.0, 1.49782),
        (-202.417, 4.5, 1.80454),
        (-336.044, 0.2, None),  # 5
        (139.484, 11.5, 1.49782),
        (1028.233, d7, None),
        (76.219, 3.5, 1.713),
        (49.804, 6.4, None),
        (-265.398, 5.5, 1.62004),  # 10
        (-52.105, 1.8, 1.59319),
        (104.322, 6.5, None),
        (-53.883, 1.8, 1.59319),
        (50.678, 5.5, 1.72825),
        (174.235, d15, None),  # 15
        (-73.17, 2.2, 1.79668),
        (99.202, 5.5, 1.7847),
        (-358.046, d18, None),
        (-396.866, 2.6, 1.78797),
        (280.141, 10.0, 1.49782),  # 20
        (-64.951, 0.2, None),
        (306.126, 7.8, 1.49782),
        (-128.834, 0.2, None),
        (104.408, 7.4, 1.49782),
        (-507.418, 0.2, None),  # 25
        (49.839, 9.7, 1.44679),
        (-636.197, 12.751, None),
        (-174.832, 2.4, 1.86994),
        (57.492, d29, None),
        (-38.368, 6.669, 1.5168),  # 30
        (-38.785, 0.2, None),
        (152.24, 2.5, 1.713),
        (52.895, 2.3, None),
        (54.069, 9.0, 1.49782),
        (-72.922, 0.2, None),  # 35
        (80.42, 8.5, 1.49782),
        (-52.472, 2.5, 1.62041),
        (-319.412, 5.0, None),
        (0.0, 69.0, 1.60881),
        (0.0, d40, None),  # 40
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
