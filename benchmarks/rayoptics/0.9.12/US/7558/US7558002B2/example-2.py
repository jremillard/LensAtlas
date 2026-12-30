"""Zoom projection lens, 14 elements, focal length 1 to 1.33, f/1.63 to 2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d11, d15, d17, d24, d28
    1: (0.987, 0.02, 1.026, 0.199, 0.008, -0.002067292),
    2: (0.631, 0.439, 0.131, 0.747, 0.294, -0.002749075),
}


def rows(d6, d11, d15, d17, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (3.015, 0.287, 1.7859),  # 1
        (12.342, 0.01, None),
        (2.787, 0.086, 1.6968),
        (1.1, 0.463, None),
        (-3.781, 0.066, 1.834),  # 5
        (1.946, d6, None),
        (33.756, 0.071, 1.84666),
        (1.738, 0.409, 1.834),
        (-4.009, 0.004, None),
        (2.542, 0.279, 1.834),  # 10
        (-10.074, d11, None),
        (1.752, 0.057, 1.713),
        (0.98, 0.142, None),
        (1.046, 0.15, 1.68893),
        (1.446, d15, None),  # 15
        (7.208, 0.13, 1.48749),
        (-2.959, d17, None),
        (3.41, 0.046, 1.51742),
        (1.464, 0.273, None),
        (-0.961, 0.056, 1.78472),  # 20
        (2.494, 0.351, 1.497),
        (-1.24, 0.01, None),
        (9.216, 0.306, 1.6968),
        (-1.798, d24, None),
        (2.586, 0.27, 1.7859),  # 25
        (-15.044, 0.513, None),
        (0.0, 1.321, 1.51633),
        (0.0, d28, None),  # 28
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
