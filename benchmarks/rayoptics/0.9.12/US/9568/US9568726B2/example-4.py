"""Endoscope objective, 6 elements, 1.005 to 0.995 mm, f/5.9 to 5.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d6
    1: (0.3185, 0.677),
    2: (0.5666, 0.4289),
}


def rows(d4, d6):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.32, 1.883),  # 1
        (0.8134, 0.6081, None),
        (-3.3652, 0.4, 1.883),
        (-7.062, d4, None),
        (1.3621, 0.48, 1.64769),  # 5
        (1.6153, d6, None),
        (0.0, 0.085, None),
        (2.7557, 1.036, 1.58144),
        (-2.7539, 0.7967, None),
        (2.9158, 1.07, 1.58913),  # 10
        (-1.4447, 0.425, 1.92286),
        (-3.866, 1.5479, None),
        (0.0, 0.6, 1.521),
        (0.0, 0.5, 1.51633),
        (0.0, 0.01, 1.513),  # 15
        (0.0, 0.5, 1.61062),  # 16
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
