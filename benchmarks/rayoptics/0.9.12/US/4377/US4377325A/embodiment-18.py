"""Zoom lens, 8 elements, 103.45 to 193 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d6, d9, d13
    1: (5.595, 42.225, 12.463, 116.957679),
    2: (26.582, 21.238, 33.45, 117.013412),
    3: (40.615, 7.205, 47.483, 116.972565),
}


def rows(d3, d6, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (84.075, 6.2, 1.641),  # 1
        (-170.085, 2.3, 1.61293),
        (190.102, d3, None),
        (-75.21, 2.0, 1.57135),
        (35.178, 4.0, 1.78472),  # 5
        (64.055, d6, None),
        (148.889, 2.2, 1.7285),
        (34.759, 7.5, 1.697),
        (-90.578, d9, None),
        (108.982, 3.0, 1.691),  # 10
        (417.251, 1.97, None),
        (-135.649, 4.2, 1.53172),
        (-368.112, d13, None),  # 13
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
