"""Zoom lens, 18 elements, 36 to 101.6 mm, f/4.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d19, d25, d31, d33
    1: (36.0, 2.6, 3.18, 1.7, 38.409235),
    2: (14.81, 7.56, 7.86, 13.37, 38.390074),
    3: (1.85, 18.81, 3.07, 19.67, 38.38775),
}


def rows(d11, d19, d25, d31, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (-72.156, 1.2, 1.8061),  # 1
        (142.05, 1.86, None),
        (-161.617, 3.16, 1.84666),
        (-52.731, 3.14, None),
        (-735.474, 0.78, 1.8061),  # 5
        (40.851, 0.12, None),
        (37.744, 2.251, 1.84666),
        (63.596, 0.8, None),
        (54.391, 0.88, 1.51633),
        (43.936, 1.25, 1.64769),  # 10
        (36.587, d11, None),
        (38.236, 1.32, 1.834),
        (24.89, 6.0, 1.6968),
        (-76.796, 0.9, 1.84666),
        (-1067.7, 0.15, None),  # 15
        (60.226, 2.39, 1.6583),
        (-268.566, 0.3, None),
        (27.864, 2.89, 1.497),
        (56.307, d19, None),
        (0.0, 1.584, None),  # 20
        (-55.982, 1.06, 1.51821),
        (-108.333, 4.269, None),
        (28.952, 0.78, 1.50378),
        (12.615, 2.0, 1.56883),
        (14.183, d25, None),  # 25
        (-28.024, 1.623, 1.50378),
        (-18.34, 0.15, None),
        (-31.514, 4.195, 1.5231),
        (-10.7388, 0.1, None),
        (-10.66, 0.8, 1.834),  # 30
        (-26.172, d31, None),
        (-22.88, 2.478, 1.7847),
        (-19.051, d33, None),  # 33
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
