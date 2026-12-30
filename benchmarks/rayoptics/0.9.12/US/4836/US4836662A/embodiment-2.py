"""Zoom lens, 11 elements, 72.45 to 193 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d19
    1: (1.514, 25.114, 53.083571),
    2: (22.25, 13.606, 64.587069),
    3: (38.809, 1.2, 76.986396),
}


def rows(d3, d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (96.453, 2.3, 1.80518),  # 1
        (46.644, 10.0, 1.66892),
        (-302.593, d3, None),
        (-143.955, 5.01, 1.80518),
        (-35.535, 1.45, 1.6516),  # 5
        (83.96, 5.1, None),
        (-45.391, 1.03, 1.6968),
        (355.038, d8, None),
        (143.478, 7.05, 1.66892),
        (-26.171, 1.01, 1.80518),  # 10
        (-81.941, 0.5, None),
        (35.182, 6.22, 1.51633),
        (-1674.665, 5.04, None),
        (-384.037, 1.35, 1.80518),
        (1056.083, 23.64, None),  # 15
        (129.285, 3.03, 1.7495),
        (-97.985, 6.56, None),
        (-26.752, 1.06, 1.7725),
        (-63.835, d19, None),  # 19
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
