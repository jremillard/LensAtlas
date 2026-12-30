"""Zoom lens, 15 elements, 50 to 150 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d24, d27
    1: (2.2983, 26.4984, 16.5886, 37.624517),
    2: (21.2566, 10.0526, 16.6232, 49.689254),
    3: (31.465, 1.1971, 2.4694, 70.357036),
}


def rows(d5, d13, d24, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (228.788, 2.86, 1.80518),  # 1
        (74.185, 6.77, 1.62299),
        (-865.877, 0.15, None),
        (50.118, 6.43, 1.61117),
        (207.889, d5, None),  # 5
        (127.402, 1.8, 1.883),
        (23.253, 6.67, None),
        (-72.016, 1.5, 1.834),
        (70.019, 1.93, None),
        (45.551, 4.39, 1.84666),  # 10
        (-45.27, 1.63, None),
        (-35.38, 1.3, 1.834),
        (-236.298, d13, None),
        (75.5, 2.73, 1.61484),
        (-267.791, 0.15, None),  # 15
        (48.745, 2.52, 1.61484),
        (150.175, 0.15, None),
        (32.305, 2.27, 1.61293),
        (52.021, 0.15, None),
        (24.694, 6.22, 1.51742),  # 20
        (-220.795, 6.57, 1.84666),
        (18.252, 4.49, None),
        (142.796, 2.64, 1.58215),
        (-40.133, d24, None),
        (-49.64, 1.4, 1.6583),  # 25
        (136.207, 3.05, 1.8061),
        (-100.624, d27, None),  # 27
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
