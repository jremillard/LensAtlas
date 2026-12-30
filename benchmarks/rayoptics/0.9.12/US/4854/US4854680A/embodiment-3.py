"""Zoom viewfinder, angular magnification 0.45 to 0.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d8
    1: (21.349, 0.71, 0.899),
    2: (15.778, 2.709, 4.472),
    3: (11.251, 1.916, 9.792),
}


def rows(d4, d6, d8):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (942.099, 1.0, 1.58144),  # 1
        (17.407, 1.938, None),
        (-153.024, 1.0, 1.58144),
        (24.249, d4, None),
        (54.974, 3.707, 1.72916),  # 5
        (-30.7, d6, None),
        (24.84, 2.752, 1.72916),
        (131.787, d8, None),
        (-52.27, 1.0, 1.59551),
        (20.389, 10.0, None),  # 10
        (0.0, 0.8, 1.50137),
        (0.0, 15.0, None),
        (0.0, 0.0, None),  # 13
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
