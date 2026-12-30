"""Telephoto lens with inner focusing, II, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 0.043  # no value depends on it

POSITIONS = {  # d10, d14, d16
    1: (0.1517, 0.0913, 0.3465845),
    2: (0.2254, 0.0176, 0.335448),
}


def rows(d10, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (0.3708, 0.0497, 1.48749),  # 1
        (-0.5589, 0.028, None),
        (-0.4576, 0.0126, 1.72342),
        (1.5258, 0.0024, None),
        (0.2533, 0.0339, 1.48749),  # 5
        (3.9656, 0.0524, None),
        (0.1501, 0.0152, 1.58913),
        (0.1992, 0.0025, None),
        (0.1975, 0.005, 1.58913),
        (0.1183, d10, None),  # 10
        (0.463, 0.0106, 1.7552),
        (1.3026, 0.0025, None),
        (1.4362, 0.0071, 1.66755),
        (0.1964, d14, None),
        (0.2269, 0.0126, 1.7552),  # 15
        (0.2853, d16, None),  # 16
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
