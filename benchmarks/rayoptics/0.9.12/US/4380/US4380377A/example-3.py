"""Zoom lens, 12 elements, 70.13 to 207.58 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d21
    1: (1.06, 39.07, 13.44, 42.398959),
    2: (25.69, 24.84, 3.05, 42.385707),
    3: (39.93, 0.46, 13.18, 42.396124),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (173.058, 2.8, 1.80518),  # 1
        (72.287, 6.6, 1.61272),
        (-519.949, 0.2, None),
        (85.883, 4.7, 1.61272),
        (1980.009, d5, None),  # 5
        (469.026, 1.5, 1.713),
        (40.848, 4.2, None),
        (-46.589, 1.5, 1.713),
        (43.733, 3.4, 1.84666),
        (1809.546, d10, None),  # 10
        (70.413, 1.5, 1.80518),
        (37.97, 5.8, 1.55963),
        (-108.476, d13, None),
        (37.23, 4.5, 1.6425),
        (235.372, 7.3, None),  # 15
        (-213.357, 2.0, 1.80518),
        (625.449, 44.75, None),
        (-20.642, 2.0, 1.8061),
        (-33.727, 0.3, None),
        (105.767, 3.5, 1.59551),  # 20
        (-154.221, d21, None),  # 21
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
