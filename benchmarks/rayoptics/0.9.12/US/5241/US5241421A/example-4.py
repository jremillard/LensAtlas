"""Zoom lens, 12 elements, 103 to 292.96 mm, f/4.5 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d14, d17, d22
    1: (3.65, 29.28, 3.03, 27.35, 45.678171),
    2: (27.42, 16.39, 15.92, 19.1, 53.894308),
    3: (52.15, 7.69, 24.62, 2.35, 70.674534),
}


def rows(d5, d9, d14, d17, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (142.724, 2.7, 1.80518),  # 1
        (82.302, 7.2, 1.48749),
        (-177.453, 0.2, None),
        (59.809, 4.4, 1.48749),
        (124.275, d5, None),  # 5
        (-85.06, 1.4, 1.83481),
        (30.673, 2.06, None),
        (35.51, 3.6, 1.80518),
        (448.95, d9, None),
        (0.0, 8.5, None),  # 10
        (-404.542, 1.6, 1.84666),
        (92.96, 2.6, None),
        (108.027, 5.3, 1.6223),
        (-41.619, d14, None),
        (39.067, 6.5, 1.48749),  # 15
        (-41.803, 1.4, 1.834),
        (-103.789, d17, None),
        (-582.258, 1.1, 1.83481),
        (43.221, 1.15, None),
        (-209.081, 1.1, 1.83481),  # 20
        (23.941, 2.9, 1.76182),
        (-831.9, d22, None),  # 22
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
