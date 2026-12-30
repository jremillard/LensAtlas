"""Wide-angle lens, 8 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d16
    1: (1e10, 46.748, 150.395637),
    2: (974.118002, 36.073, 160.789636),
}


def rows(d4, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (236.172, 12.602, 1.713),  # 1
        (491.236, 0.487, None),
        (108.239, 4.472, 1.51112),
        (63.712, d4, None),
        (211.394, 4.473, 1.5168),  # 5
        (45.182, 24.39, None),
        (177.731, 41.87, 1.77551),
        (-379.485, 14.413, None),
        (680.549, 8.25, 1.741),
        (-138.38, 7.962, None),  # 10
        (-136.141, 10.586, 1.80518),
        (193.959, 6.504, None),
        (-126.253, 8.13, 1.62135),
        (-68.525, 0.487, None),
        (2278.007, 12.195, 1.6405),  # 15
        (-97.515, d16, None),  # 16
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
out["m_2"] = abs(magnification(lens))
print(json.dumps(out))
