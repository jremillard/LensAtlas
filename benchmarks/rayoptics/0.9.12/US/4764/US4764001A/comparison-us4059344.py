"""Endoscope objective, 5 elements, focused by moving elements 3 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.049  # no value depends on it

POSITIONS = {  # object distance, d5, d10, d11
    1: (10.5965, 0.5616, 1.3827, -4.47548e-05),
    2: (1.56986, 0.1682, 1.776, -5.23766e-05),
    3: (1.2755, 0.077, 1.8673, -0.0001271181),
}


def rows(d5, d10, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (2.7033, 0.2747, 1.51633),  # 1
        (0.5675, 0.9851, None),
        (0.0, 0.1688, None),
        (-2.7559, 0.471, 1.6968),
        (-1.3991, d5, None),  # 5
        (7.7147, 0.471, 1.6968),
        (-2.2877, 0.0784, None),
        (3.0546, 0.7849, 1.6968),
        (-1.1111, 0.2747, 1.78472),
        (16.9937, d10, None),  # 10
        (0.0, d11, None),  # 11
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
print(json.dumps(out))
