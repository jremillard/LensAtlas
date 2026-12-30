"""Telephoto lens, 10 elements, 200 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d13, d18
    1: (21.0, 32.2, 72.089219),
    2: (35.49, 17.71, 72.085717),
}


def rows(d10, d13, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (123.12, 19.0, 1.497),  # 1
        (-430.59, 0.72, None),
        (89.981, 13.2, 1.497),
        (255.652, 6.0, None),
        (-704.106, 4.7, 1.65412),  # 5
        (110.405, 18.0, None),
        (67.274, 15.55, 1.497),
        (502.839, 0.5, None),
        (44.766, 4.5, 1.6968),
        (34.941, d10, None),  # 10
        (-1069.676, 6.0, 1.84666),
        (-106.363, 2.5, 1.6134),
        (57.199, d13, None),
        (-35.135, 4.4, 1.65412),
        (-475.931, 8.49, 1.6516),  # 15
        (-42.493, 0.15, None),
        (96.893, 5.5, 1.618),
        (-241.315, d18, None),  # 18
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
print(json.dumps(out))
