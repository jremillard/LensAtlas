"""Zoom lens, 13 elements, 80 to 195.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d14, d24
    1: (3.034, 30.9642, 17.2245, 41.3804),
    2: (43.1505, 1.3584, 6.7138, 41.3807),
}


def rows(d5, d11, d14, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (109.097, 1.7, 1.80518),  # 1
        (62.65, 8.1, 1.62041),
        (-716.0, 0.1, None),
        (132.855, 4.0, 1.51009),
        (607.3523, d5, None),  # 5
        (-300.0, 1.0, 1.78797),
        (53.0, 6.1, 1.7552),
        (-40.0, 0.9, 1.58144),
        (56.331, 4.1, None),
        (-44.35, 1.1, 1.58913),  # 10
        (179.1653, d11, None),
        (155.0, 5.5, 1.62041),
        (-31.792, 0.9, 1.7552),
        (-68.9169, d14, None),
        (0.0, 1.5, None),  # 15
        (41.667, 5.3, 1.67025),
        (217.9, 2.0, None),
        (-692.473, 2.0, 1.79504),
        (299.735, 18.5, None),
        (0.0, 34.9, None),  # 20
        (-23.344, 2.4, 1.80218),
        (-36.158, 0.2, None),
        (72.0, 5.3, 1.58267),
        (-331.3933, d24, None),  # 24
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
