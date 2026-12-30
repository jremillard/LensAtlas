"""Zoom projection lens, 1.3 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it
DISTANCE = 75.39  # of the object

POSITIONS = {  # d6, d11, d14, d16, d21
    1: (0.411, 0.869, 0.113, 0.048, 0.041),
    2: (0.313, 0.265, 0.794, 0.078, 0.032),
    3: (0.186, 0.113, 0.752, 0.377, 0.053),
}


def rows(d6, d11, d14, d16, d21):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (3.351, 0.226, 1.713),  # 1
        (-227.505, 0.006, None),
        (2.674, 0.071, 1.497),
        (0.779, 0.455, None),
        (-1.697, 0.055, 1.80518),  # 5
        (2.288, d6, None),
        (440.723, 0.055, 1.84666),
        (1.852, 0.326, 1.8061),
        (-2.198, 0.093, None),
        (3.281, 0.205, 1.84666),  # 10
        (-4.0, d11, None),
        (-28.982, 0.211, 1.8061),
        (-1.403, 0.053, 1.68893),
        (-13.33, d14, None),
        (-13.091, 0.103, 1.68893),  # 15
        (-2.037, d16, None),
        (1.344, 0.038, 1.51633),
        (0.842, 0.242, None),
        (-0.765, 0.047, 1.80518),
        (1.505, 0.361, 1.62041),  # 20
        (-1.193, d21, None),
        (3.851, 0.364, 1.62041),
        (-1.644, 0.006, None),
        (2.884, 0.236, 1.713),
        (-16.751, 0.291, None),  # 25
        (0.0, 1.228, 1.5168),
        (0.0, 0.002070954, None),  # 27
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["m_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["m_2"] = magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["m_3"] = magnification(lens)
print(json.dumps(out))
