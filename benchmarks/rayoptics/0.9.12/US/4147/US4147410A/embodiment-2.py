"""Zoom lens, 13 elements, 24 to 50 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d24
    1: (1.7, 55.52492),
    2: (15.7, 44.54343),
    3: (35.5, 36.76426),
}


def rows(d11, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (88.282, 5.5, 1.6129),  # 1
        (245.72, 0.2, None),
        (68.959, 1.5, 1.7425),
        (22.913, 8.0, None),
        (106.47, 4.5, 1.7352),  # 5
        (-122.3, 1.0, 1.7003),
        (36.438, 3.9, None),
        (131.29, 1.2, 1.713),
        (80.156, 2.5, None),
        (30.936, 4.0, 1.6259),  # 10
        (59.16, d11, None),
        (53.715, 3.5, 1.5891),
        (-80.203, 1.0, 1.5762),
        (-152.44, 0.1, None),
        (21.005, 4.0, 1.5168),  # 15
        (115.51, 0.1, None),
        (24.086, 2.0, 1.5168),
        (34.24, 4.0, None),
        (-75.602, 1.8, 1.7569),
        (19.944, 2.9, None),  # 20
        (-66.497, 2.7, 1.651),
        (-31.604, 0.1, None),
        (114.9, 3.0, 1.651),
        (-49.29, d24, None),  # 24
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
