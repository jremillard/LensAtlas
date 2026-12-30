"""Viewfinder, 11 elements, angular magnification 0.423 to 1.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (29.936, 18.038),
    2: (18.186, 52.037),
}


def rows(d6, d16):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (-94.23, 5.81, 1.51633),  # 1
        (-9.648, 1.86, None),
        (14.432, 3.51, 1.51633),
        (29.228, 6.85, None),
        (12.737, 3.98, 1.7725),  # 5
        (21.439, d6, None),
        (15.692, 2.5, 1.60311),
        (-18.888, 0.2, None),
        (8.254, 3.0, 1.60311),
        (12.454, 2.95, None),  # 10
        (-11.28, 2.0, 1.84666),
        (8.309, 1.4, None),
        (-16.69, 3.0, 1.713),
        (-10.741, 0.2, None),
        (18.715, 4.0, 1.48749),  # 15
        (-13.247, d16, None),
        (-107.395, 2.65, 1.50137),
        (-18.0, 27.1, None),
        (200.0, 2.5, 1.48171),
        (-34.0, 0.3, None),  # 20
        (34.0, 2.5, 1.49171),
        (-200.0, 17.0, None),
        (0.0, 0.0, None),  # 23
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
print(json.dumps(out))
