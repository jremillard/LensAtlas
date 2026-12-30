"""Wide zoom projection lens, 43 to 58 mm, F/2.5 to F/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d15
    1: (21.401, 4.0, 17.653),
    2: (8.59, 26.13, 8.33),
}


def rows(d6, d11, d15):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (75.81, 2.0, 1.793123),  # 1
        (32.21, 8.56, None),
        (459.27, 1.65, 1.700293),
        (66.01, 0.3, None),
        (41.21, 3.78, 1.85647),  # 5
        (52.44, d6, None),
        (828.0, 4.22, 1.792987),
        (-122.09, 26.15, None),
        (73.27, 11.0, 1.489414),
        (-31.06, 3.0, 1.599718),  # 10
        (-55.54, d11, None),
        (53.24, 11.0, 1.85647),
        (55.74, 12.38, None),
        (-58.56, 1.5, 1.585376),
        (58.56, d15, None),  # 15
        (-153.15, 1.8, 1.85647),
        (68.0, 11.23, 1.700293),
        (-68.0, 0.3, None),
        (160.09, 6.93, 1.700293),
        (-160.09, 0.3, None),  # 20
        (82.44, 7.23, 1.700293),
        (0.0, 9.5, None),
        (0.0, 40.0, 1.519039),
        (0.0, 10.0, None),
        (0.0, 0.0, None),  # 25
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
print(json.dumps(out))
