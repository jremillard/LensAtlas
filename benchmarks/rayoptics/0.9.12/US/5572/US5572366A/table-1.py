"""Reproduction lens, 7 elements, 263.98 to 233.47 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d12, d14
    1: (2.0, 3.08, 497.0957),
    2: (13.9, 17.36, 656.9042),
    3: (18.85, 12.44, 316.3939),
}


def rows(d2, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-107.46, 2.8, 1.51825),  # 1
        (-272.5, d2, None),
        (81.262, 10.15, 1.66152),
        (-161.88, 8.15, None),
        (-130.0, 3.42, 1.63004),  # 5
        (64.35, 4.01, None),
        (113.0, 7.6, 1.72794),
        (-113.0, 4.01, None),
        (-64.35, 3.42, 1.63004),
        (130.0, 8.15, None),  # 10
        (161.88, 10.15, 1.66152),
        (-81.262, d12, None),
        (272.5, 2.8, 1.51825),
        (107.46, d14, None),  # 14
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
