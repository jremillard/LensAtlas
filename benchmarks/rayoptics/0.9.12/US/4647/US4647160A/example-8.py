"""Zoom lens, 13 elements, 100 to 282.8 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d20, d23
    1: (162.172, 13.745, 124.908996),
    2: (46.79, 83.638, 124.944146),
    3: (4.415, 156.22, 124.991076),
}


def rows(d9, d20, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (493.48, 22.6, 1.58913),  # 1
        (43207.35, 0.56, None),
        (271.1, 7.23, 1.804),
        (83.08, 36.24, None),
        (1141.79, 20.35, 1.63636),  # 5
        (-169.91, 5.28, 1.816),
        (348.65, 8.15, None),
        (134.93, 11.19, 1.84666),
        (216.32, d9, None),
        (193.19, 9.57, 1.6516),  # 10
        (-2225.65, 9.47, None),
        (104.05, 14.53, 1.6516),
        (300.97, 0.56, None),
        (101.53, 15.09, 1.6516),
        (286.37, 4.5, None),  # 15
        (-13040.32, 13.16, 1.84666),
        (-295.65, 5.62, 1.80518),
        (64.59, 10.12, None),
        (443.95, 11.21, 1.7495),
        (-197.19, d20, None),  # 20
        (-224.63, 4.88, 1.804),
        (-925.08, 17.63, 1.57501),
        (-166.38, d23, None),  # 23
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
