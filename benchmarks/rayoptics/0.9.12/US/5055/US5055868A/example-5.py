"""Viewfinder, 9 elements, angular magnification 0.2 to 1.19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (51.29, 12.88, 23.5),
    2: (27.7, 23.54, 23.5),
    3: (16.18, 53.88, 23.5),
}


def rows(d6, d14, d16):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-20.02, 4.0, 1.6968),  # 1
        (-10.16, 0.3, None),
        (21.02, 4.0, 1.48749),
        (-17.92, 12.21, None),
        (12.93, 4.0, 1.50137),  # 5
        (98.42, d6, None),
        (20.64, 3.0, 1.51633),
        (-26.74, 0.2, None),
        (9.64, 3.0, 1.51633),
        (-267.23, 2.28, None),  # 10
        (-14.49, 2.0, 1.80518),
        (9.64, 2.48, None),
        (67.21, 3.0, 1.71299),
        (-11.21, d14, None),
        (18.0, 3.0, 1.50137),  # 15
        (0.0, d16, None),
        (34.96, 3.0, 1.71299),
        (-35.06, 16.0, None),
        (0.0, 0.0, None),  # 19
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
