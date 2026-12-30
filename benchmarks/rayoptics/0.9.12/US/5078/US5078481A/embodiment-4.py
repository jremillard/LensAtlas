"""Zoom lens, 11 elements, 36.19 to 109 mm, f/2.8 to 6.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d20, d22
    1: (21.9, 12.74, 2.33, 8.976393),
    2: (10.06, 3.54, 13.98, 24.121377),
    3: (0.96, 0.48, 20.72, 46.847212),
}


def rows(d4, d14, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-70.39, 1.7, 1.7725),  # 1
        (28.43, 2.74, None),
        (34.05, 4.43, 1.72825),
        (840.53, d4, None),
        (48.56, 2.94, 1.51633),  # 5
        (-79.92, 0.2, None),
        (31.72, 4.9, 1.57135),
        (-26.41, 4.02, 1.84666),
        (783.46, 2.0, None),
        (0.0, 4.2, None),  # 10
        (64.27, 0.83, 1.834),
        (27.05, 1.47, None),
        (57.96, 3.2, 1.69895),
        (-40.65, d14, None),
        (126.64, 4.08, 1.58144),  # 15
        (-34.65, 4.01, None),
        (-25.41, 1.2, 1.834),
        (670.05, 0.82, None),
        (-146.99, 1.5, 1.62299),
        (72.48, d20, None),  # 20
        (-95.96, 2.0, 1.60311),
        (-243.02, d22, None),  # 22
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
