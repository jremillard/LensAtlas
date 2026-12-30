"""Zoom lens, 16 elements, 8.62 to 50.2 mm, f/1.23 to 1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.43  # no value depends on it

POSITIONS = {  # d5, d10, d12, d31
    1: (1.0, 20.282, 3.265, 6.480796),
    2: (12.361, 7.033, 5.153, 6.480632),
    3: (19.747, 2.9, 1.9, 6.480789),
}


def rows(d5, d10, d12, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (58.48, 1.6, 1.80518),  # 1
        (28.986, 8.0, 1.5168),
        (-338.455, 0.1, None),
        (30.342, 5.6, 1.713),
        (220.457, d5, None),  # 5
        (357.143, 0.8, 1.7725),
        (11.261, 3.6, None),
        (-16.26, 0.8, 1.691),
        (13.333, 3.5, 1.80518),
        (-136.086, d10, None),  # 10
        (-23.226, 0.9, 1.80741),
        (-230.519, d12, None),
        (-58.3, 2.6, 1.691),
        (-22.541, 0.1, None),
        (51.308, 3.4, 1.691),  # 15
        (-51.308, 0.5, None),
        (0.0, 7.0, 1.5168),
        (0.0, 2.5, None),
        (0.0, 4.0, None),
        (30.868, 3.7, 1.691),  # 20
        (-93.078, 2.8, None),
        (-22.961, 1.2, 1.80518),
        (-177.452, 8.3, None),
        (44.937, 3.6, 1.5725),
        (-31.22, 0.1, None),  # 25
        (18.874, 0.9, 1.80518),
        (11.61, 2.8, None),
        (17.029, 3.6, 1.56883),
        (-72.643, 5.0, None),
        (0.0, 4.0, 1.5168),  # 30
        (0.0, d31, None),  # 31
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
