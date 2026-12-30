"""Camera lens, 9 elements, 200 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d11
    1: (1e10, 40.673, 22.201),
    2: (2086.4, 57.673, 5.201),
}


def rows(d6, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (207.5, 14.0, 1.50032),  # 1
        (-491.363, 0.3, None),
        (112.869, 15.5, 1.50032),
        (-610.0, 0.65, None),
        (-483.0, 5.0, 1.7552),  # 5
        (432.252, d6, None),
        (-393.0, 7.5, 1.79504),
        (-125.0, 2.6, 1.4645),
        (330.0, 21.5, None),
        (-161.181, 3.4, 1.4645),  # 10
        (64.939, d11, None),
        (138.5, 7.0, 1.6968),
        (-184.0, 2.0, 1.69895),
        (184.0, 7.0, 1.6968),
        (-132.984, 95.268131, None),  # 15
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
