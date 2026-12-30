"""Zoom projection lens, 1.25 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it
DISTANCE = 74.37  # of the object

POSITIONS = {  # d9, d15, d17, d20, d22
    1: (0.549, 0.685, 0.581, 0.031, 0.397),
    2: (0.402, 0.554, 0.474, 0.226, 0.588),
    3: (0.263, 0.37, 0.446, 0.501, 0.664),
}


def rows(d9, d15, d17, d20, d22):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (4.176, 0.618, 1.56384),  # 1
        (12.333, 0.008, None),
        (2.436, 0.135, 1.804),
        (1.444, 0.555, None),
        (1.978, 0.094, 1.804),  # 5
        (1.162, 0.456, None),
        (-3.789, 0.094, 1.80518),
        (1.014, 0.431, 1.834),
        (2.159, d9, None),
        (5.863, 1.202, 1.801),  # 10
        (-2.966, 0.008, None),
        (2.046, 0.47, 1.801),
        (17.2, 0.008, None),
        (1.188, 0.065, 1.48749),
        (0.861, d15, None),  # 15
        (22.412, 0.065, 1.6968),
        (2.283, d17, None),
        (1.532, 0.049, 1.63854),
        (1.015, 0.237, 1.52249),
        (-2.318, d20, None),  # 20
        (1.281, 0.048, 1.60562),
        (0.912, d22, None),
        (-1.02, 0.059, 1.84666),
        (4.206, 0.397, 1.48749),
        (-1.195, 0.008, None),  # 25
        (5.481, 0.52, 1.56384),
        (-1.81, 0.008, None),
        (4.479, 0.517, 1.804),
        (-21.449, 0.575, None),
        (0.0, 1.464, 1.5168),  # 30
        (0.0, -0.0009177909, None),  # 31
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
