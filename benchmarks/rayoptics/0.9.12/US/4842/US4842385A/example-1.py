"""Zoom lens, 13 elements, 76.84 to 189.52 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d23
    1: (1.16, 18.68, 49.62455),
    2: (26.51, 15.82, 48.70661),
    3: (63.38, 5.11, 43.04718),
}


def rows(d3, d8, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (77.18, 2.42, 1.80518),  # 1
        (43.88, 10.45, 1.58267),
        (-294.75, d3, None),
        (-584.03, 1.28, 1.7725),
        (50.01, 1.78, None),  # 5
        (-52.8, 2.01, 1.7725),
        (28.93, 3.38, 1.84666),
        (198.07, d8, None),
        (214.01, 3.9, 1.60729),
        (-42.52, 0.2, None),  # 10
        (40.91, 5.18, 1.51742),
        (-32.9, 1.44, 1.80518),
        (357.44, 1.0, None),
        (0.0, 23.93, None),
        (97.29, 3.79, 1.53256),  # 15
        (-83.34, 0.1, None),
        (113.55, 1.9, 1.7859),
        (36.07, 3.47, 1.56732),
        (138.27, 10.65, None),
        (-374.98, 3.53, 1.65844),  # 20
        (-43.35, 10.85, None),
        (-24.92, 2.39, 1.62374),
        (3882.89, d23, None),  # 23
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
