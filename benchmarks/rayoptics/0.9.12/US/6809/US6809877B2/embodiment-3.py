"""Zoom projection lens, 1.23 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it
DISTANCE = 83.2  # of the object

POSITIONS = {  # d6, d10, d13, d15
    1: (0.376, 0.775, 0.185, 0.037),
    2: (0.312, 0.34, 0.615, 0.106),
    3: (0.214, 0.336, 0.445, 0.378),
}


def rows(d6, d10, d13, d15):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (3.991, 0.211, 1.7725),  # 1
        (-253.569, 0.007, None),
        (2.16, 0.082, 1.497),
        (0.786, 0.42, None),
        (-1.92, 0.063, 1.8081),  # 5
        (2.14, d6, None),
        (-2.055, 0.181, 1.834),
        (-1.474, 0.007, None),
        (2.193, 0.213, 1.84666),
        (-5.103, d10, None),  # 10
        (7.502, 0.176, 1.58913),
        (-1.22, 0.061, 1.53172),
        (26.69, d13, None),
        (12.626, 0.137, 1.58913),
        (-2.224, d15, None),  # 15
        (1.422, 0.043, 1.84666),
        (0.949, 0.238, None),
        (-0.699, 0.054, 1.84666),
        (2.214, 0.332, 1.62041),
        (-1.055, 0.007, None),  # 20
        (7.52, 0.328, 1.6968),
        (-1.531, 0.007, None),
        (3.554, 0.231, 1.80518),
        (-6.081, 0.487, None),
        (0.0, 1.298, 1.5168),  # 25
        (0.0, -0.002767424, None),  # 26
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
