"""Zoom copying lens, 136 mm F/8, magnification 0.64 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d12, d14
    1: (9.442, 10.157, 189.0),
    2: (3.0, 3.0, 255.904),
    3: (18.894, 20.659, 327.7),
}


def rows(d2, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-87.366, 3.0, 1.70154),  # 1
        (-138.841, d2, None),
        (31.604, 4.441, 1.6968),
        (63.302, 2.151, None),
        (257.538, 1.334, 1.59551),  # 5
        (30.099, 4.402, None),
        (64.386, 3.024, 1.744),
        (-64.386, 4.402, None),
        (-30.099, 1.334, 1.59551),
        (-257.538, 2.151, None),  # 10
        (-63.302, 4.441, 1.6968),
        (-31.604, d12, None),
        (138.841, 3.0, 1.70154),
        (87.366, d14, None),  # 14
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_1"] = None  # this program cannot calculate it
out["total"] = None  # this program cannot calculate it
out["bf_2"] = None  # this program cannot calculate it
out["bf_3"] = None  # this program cannot calculate it
print(json.dumps(out))
