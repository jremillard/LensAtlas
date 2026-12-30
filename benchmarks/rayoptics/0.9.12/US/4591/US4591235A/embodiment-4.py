"""Zoom lens, 13 elements, 28.8 to 82.5 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14, d17, d23
    1: (42.42, 4.2, 18.78, 38.401821),
    2: (14.56, 11.51, 11.47, 45.600831),
    3: (0.8, 21.48, 1.5, 55.356026),
}


def rows(d8, d14, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.7, 1.7725),  # 1
        (46.512, 6.2, None),
        (419.342, 6.22, 1.80741),
        (-74.038, 0.12, None),
        (-216.486, 1.6, 1.7725),  # 5
        (33.619, 1.8, None),
        (31.816, 3.0, 1.84666),
        (43.525, d8, None),
        (36.866, 1.1, 1.834),
        (18.475, 7.8, 1.6968),  # 10
        (-35.926, 1.1, 1.75),
        (-105.234, 0.12, None),
        (30.137, 2.6, 1.618),
        (82.003, d14, None),
        (-110.161, 2.2, 1.80518),  # 15
        (-25.752, 1.0, 1.7495),
        (37.69, d17, None),
        (140.406, 4.8, 1.671),
        (-33.731, 0.12, None),
        (198.465, 3.2, 1.67),  # 20
        (-73.957, 2.31, None),
        (-27.272, 1.4, 1.7552),
        (-147.561, d23, None),  # 23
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
