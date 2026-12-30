"""Zoom lens, 7 elements, 38 to 76 mm, f/3.5 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11, d13
    1: (12.468, 1.087, 7.919647),
    2: (6.01, 19.965, 7.90729),
    3: (1.444, 46.622, 7.908182),
}


def rows(d7, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (13.124, 2.15, 1.788),  # 1
        (44.214, 0.66, None),
        (-54.337, 0.8, 1.64328),
        (12.657, 5.04, None),
        (34.314, 0.75, 1.84666),  # 5
        (18.546, 2.7, 1.741),
        (-25.026, d7, None),
        (-58.524, 3.85, 1.58144),
        (-16.432, 2.13, None),
        (-14.162, 1.27, 1.7725),  # 10
        (151.442, d11, None),
        (326.512, 6.68, 1.62041),
        (-52.396, d13, None),  # 13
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
