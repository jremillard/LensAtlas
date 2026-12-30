"""Zoom viewfinder, angular magnification 0.35 to 0.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14
    1: (14.42, 40.48),
    2: (9.04, 44.29),
    3: (5.23, 49.67),
}


def rows(d6, d14):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (37.0, 5.0, 1.7725),  # 1
        (-25.73, 0.5, None),
        (30.0, 4.0, 1.6968),
        (-70.0, 11.0, None),
        (22.0, 4.0, 1.6968),  # 5
        (-25.0, d6, None),
        (13.0, 2.8, 1.6968),
        (-20.0, 3.0, None),
        (-15.0, 1.2, 1.80518),
        (20.0, 3.0, None),  # 10
        (27.0, 2.8, 1.6968),
        (-12.6, 2.0, None),
        (26.0, 3.0, 1.51633),
        (-26.0, d14, None),
        (50.0, 3.0, 1.51633),  # 15
        (-21.98, 16.0, None),
        (0.0, 0.0, None),  # 17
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
