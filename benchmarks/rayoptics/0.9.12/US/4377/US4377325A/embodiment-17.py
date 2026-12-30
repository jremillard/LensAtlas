"""Zoom lens, 8 elements, 103.28 to 193.59 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d6, d9, d13
    1: (4.908, 43.74, 8.179, 119.490484),
    2: (26.961, 21.687, 30.232, 119.528348),
    3: (41.761, 6.887, 45.032, 119.529761),
}


def rows(d3, d6, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (84.518, 2.5, 1.6398),  # 1
        (46.0, 5.74, 1.641),
        (198.951, d3, None),
        (-78.795, 2.13, 1.56883),
        (36.692, 4.27, 1.78472),  # 5
        (66.303, d6, None),
        (170.898, 2.67, 1.72825),
        (36.304, 7.48, 1.697),
        (-89.32, d9, None),
        (96.33, 4.0, 1.6516),  # 10
        (249.545, 2.43, None),
        (-135.661, 4.0, 1.53256),
        (-255.847, d13, None),  # 13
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
