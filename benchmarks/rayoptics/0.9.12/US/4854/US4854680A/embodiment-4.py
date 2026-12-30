"""Zoom viewfinder, angular magnification 0.45 to 0.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d9
    1: (23.108, 0.5, 0.8),
    2: (14.095, 3.309, 7.344),
    3: (8.313, 0.5, 16.015),
}


def rows(d4, d7, d9):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (494.598, 1.0, 1.804),  # 1
        (38.387, 3.752, None),
        (-53.422, 1.0, 1.55963),
        (33.062, d4, None),
        (100.077, 2.397, 1.80518),  # 5
        (30.804, 7.088, 1.72916),
        (-49.534, d7, None),
        (36.01, 4.301, 1.883),
        (-196.828, d9, None),
        (-95.438, 1.0, 1.58913),  # 10
        (23.21, 10.9, None),
        (0.0, 0.8, 1.50137),
        (0.0, 14.1, None),
        (0.0, 0.0, None),  # 14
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


def angular_magnification(opm):
    """Paraxial, for the ray through the middle of the stop, the pupil of the eye."""
    ray = opm["analysis_results"]["parax_data"].pr_ray
    return abs(float(ray[-2][1]) / float(ray[0][1]))


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["gamma_1"] = angular_magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["gamma_2"] = angular_magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))
