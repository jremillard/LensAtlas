"""Magnifying endoscope objective, 9 elements, 1 to 1.52 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d9, d10, d13
    1: (0.698, 0.129, 0.105, 1.057),
    2: (0.208, 0.619, 1.002, 0.16),
}


def rows(d7, d9, d10, d13):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (6.954, 0.314, 1.883),  # 1
        (0.873, 0.483, None),
        (0.0, 0.21, 1.699),
        (0.0, 0.402, None),
        (0.0, 0.244, 1.883),  # 5
        (0.714, 0.705, 1.4388),
        (-1.328, d7, None),
        (2.835, 0.44, 1.4875),
        (-1.16, d9, None),
        (0.0, d10, None),  # 10
        (0.0, 0.489, 1.7283),
        (-0.666, 0.21, 1.883),
        (3.004, d13, None),
        (1.557, 0.747, 1.5317),
        (0.0, 0.119, None),  # 15
        (2.582, 1.034, 1.4388),
        (-1.074, 0.279, 1.9229),
        (-2.909, 0.861, None),
        (0.0, 2.235, 1.5592),
        (0.0, 0.21, 1.5163),  # 20
        (0.0, 0.0, None),  # 21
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
print(json.dumps(out))
