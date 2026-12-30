"""Zoom projection lens, 1.25 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it
DISTANCE = 70.2  # of the object

POSITIONS = {  # d6, d12, d15, d17
    1: (0.208, 0.303, 0.082, 0.245),
    2: (0.154, 0.19, 0.168, 0.327),
    3: (0.112, 0.065, 0.25, 0.413),
}


def rows(d6, d12, d15, d17):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (6.663, 0.118, 1.7725),  # 1
        (-5.514, 0.006, None),
        (2.734, 0.041, 1.48749),
        (0.688, 0.305, None),
        (-0.953, 0.04, 1.64769),  # 5
        (7.212, d6, None),
        (-3.6, 0.121, 1.8061),
        (-1.171, 0.006, None),
        (1.094, 0.153, 1.83481),
        (-11.515, 0.239, None),  # 10
        (-2.208, 0.037, 1.48749),
        (1.075, d12, None),
        (1.005, 0.026, 1.834),
        (0.607, 0.173, 1.62041),
        (-2.285, d15, None),  # 15
        (1.536, 0.026, 1.84666),
        (0.855, d17, None),
        (-0.584, 0.034, 1.84666),
        (3.613, 0.242, 1.603),
        (-0.801, 0.006, None),  # 20
        (22.216, 0.186, 1.83481),
        (-1.36, 0.006, None),
        (2.345, 0.146, 1.84666),
        (-10.579, 0.415, None),
        (0.0, 0.901, 1.5168),  # 25
        (0.0, 0.0002891959, None),  # 26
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
