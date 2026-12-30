"""Zoom lens, 10 elements, 100 to 183 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d18, d20
    1: (73.17, 3.79, 136.164172),
    2: (30.36, 32.37, 136.185444),
    3: (2.57, 66.33, 136.207315),
}


def rows(d8, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (374.93, 11.66, 1.60311),  # 1
        (-1407.76, 0.69, None),
        (581.66, 4.98, 1.8061),
        (61.37, 17.44, None),
        (721.08, 4.39, 1.7725),  # 5
        (123.67, 7.67, None),
        (94.58, 11.69, 1.80518),
        (368.29, d8, None),
        (231.88, 8.58, 1.5725),
        (-232.39, 6.9, None),  # 10
        (62.52, 10.22, 1.713),
        (264.24, 13.95, None),
        (-175.13, 10.82, 1.84666),
        (67.54, 3.82, None),
        (3053.4, 6.11, 1.59551),  # 15
        (-264.5, 0.69, None),
        (558.05, 9.17, 1.63636),
        (-78.28, d18, None),
        (137.93, 5.17, 1.48749),
        (116.59, d20, None),  # 20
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
