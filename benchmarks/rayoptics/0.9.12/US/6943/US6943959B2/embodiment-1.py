"""Endoscope objective with two magnifications, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d14, d19
    1: (2.233, 0.272, -0.02447666),
    2: (0.359, 2.147, -0.02505287),
}


def rows(d7, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.2868, 1.883),  # 1
        (0.7535, 0.5593, None),
        (0.0, 1.9728, 1.8061),
        (0.0, 0.3944, None),
        (-1.8851, 0.1793, 1.69895),  # 5
        (0.0, 0.7171, 1.51633),
        (-1.3432, d7, None),
        (2.5757, 1.7927, 1.755),
        (-3.8567, 0.5737, None),
        (-1.6457, 0.2868, 1.69895),  # 10
        (-4.7739, 0.1793, None),
        (32.9057, 0.8605, 1.72916),
        (9.6042, 0.0717, None),
        (0.0, d14, None),
        (0.0, 0.4446, 1.514),  # 15
        (0.0, 1.4342, None),
        (0.0, 0.5737, 1.51633),
        (0.0, 0.5737, 1.52),
        (0.0, d19, None),  # 19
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
