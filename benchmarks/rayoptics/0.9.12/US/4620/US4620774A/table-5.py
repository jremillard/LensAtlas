"""Telephoto lens, 8 elements, 174.05 to 200.19 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d8, d16
    1: (1e10, 29.88, 8.68, 60.36414),
    2: (2047.4, 19.89, 18.67, 60.36439),
}


def rows(d5, d8, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (81.0, 8.0, 1.487),  # 1
        (-1999.8, 0.2, None),
        (70.0, 9.0, 1.487),
        (-473.01, 3.0, 1.728),
        (172.76, d5, None),  # 5
        (91.05, 7.0, 1.62),
        (-154.0, 2.5, 1.806),
        (373.2, d8, None),
        (0.0, 2.0, None),
        (-400.0, 2.5, 1.72),  # 10
        (36.0, 2.67, None),
        (-1474.7, 2.0, 1.62),
        (15.18, 8.0, 1.624),
        (-93.0, 3.5, None),
        (0.0, 16.215, 1.517),  # 15
        (0.0, d16, None),  # 16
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
out["m_near"] = magnification(lens)
print(json.dumps(out))
