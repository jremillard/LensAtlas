"""Zoom lens, 13 elements, 72.5 to 48.3 mm, f/2.97 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d17, d26
    1: (3.0, 22.882, 9.0, 14.731264),
    2: (17.269, 11.556, 16.0, 14.731343),
    3: (34.315, 2.5, 21.0, 14.731377),
}


def rows(d6, d12, d17, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (299.533, 3.0, 1.67),  # 1
        (43.743, 10.0, None),
        (-324.13, 2.5, 1.67),
        (83.499, 0.1, None),
        (60.426, 7.0, 1.65016),  # 5
        (-359.476, d6, None),
        (78.555, 6.0, 1.618),
        (-160.001, 1.0, None),
        (59.4, 3.0, 1.84666),
        (35.032, 2.0, None),  # 10
        (38.68, 5.0, 1.63854),
        (253.937, d12, None),
        (46.059, 6.0, 1.7552),
        (-161.049, 2.0, 1.61293),
        (40.296, 8.0, None),  # 15
        (-100.223, 3.0, 1.68893),
        (51.666, d17, None),
        (-162.014, 3.0, 1.80518),
        (164.804, 12.0, 1.62041),
        (-51.16, 0.1, None),  # 20
        (133.999, 7.0, 1.62041),
        (-203.262, 0.1, None),
        (70.899, 6.0, 1.62041),
        (178.783, 5.0, None),
        (0.0, 40.0, 1.5168),  # 25
        (0.0, d26, None),  # 26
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
