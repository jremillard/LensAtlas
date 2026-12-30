"""Projection lens, 13 elements, 1.0029 to 1.003 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d8, d10, d15, d25
    1: (1e10, 0.354, 0.929, 0.224, -0.0232235),
    2: (75.105, 0.37, 0.91, 0.227, -0.02228841),
}


def rows(d8, d10, d15, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (2.189, 0.437, 1.713),  # 1
        (5.223, 0.044, None),
        (1.517, 0.217, 1.834),
        (0.928, 0.227, None),
        (1.786, 0.165, 1.834),  # 5
        (0.867, 0.232, None),
        (-24.58, 0.136, 1.84665),
        (1.211, d8, None),
        (0.0, 0.21, 1.84665),
        (-2.622, d10, None),  # 10
        (0.0, 0.274, 1.497),
        (-1.437, 0.835, None),
        (2.321, 0.255, 1.84665),
        (-1.582, 0.158, 1.834),
        (1.582, d15, None),  # 15
        (-18.802, 0.355, 1.497),
        (-0.9, 0.149, 1.84665),
        (-1.791, 0.182, None),
        (3.342, 0.432, 1.497),
        (-1.788, 0.004, None),  # 20
        (5.712, 0.373, 1.497),
        (-1.535, 0.166, 1.84665),
        (-3.988, 0.748, None),
        (0.0, 1.321, 1.51633),
        (0.0, d25, None),  # 25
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
out["f_group1"] = None  # this program cannot calculate it
out["f_group4"] = None  # this program cannot calculate it
print(json.dumps(out))
