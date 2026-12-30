"""Zoom copying lens, 5 elements, 177.8 to 201 mm, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d6, d8, d10
    1: (504.405894, 21.12, 4.46, 10.87, 242.0847),
    2: (456.589046, 8.49, 4.71, 3.41, 309.6874),
    3: (390.808774, 4.0, 4.8, 0.8, 382.4777),
    4: (318.144413, 7.86, 4.72, 3.45, 448.712),
    5: (239.377123, 20.05, 4.49, 11.82, 507.0479),
}


def rows(d2, d6, d8, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (-212.0, 4.0, 1.67),  # 1
        (0.0, d2, None),
        (46.33, 5.7, 1.7495),
        (153.89, 8.1, None),
        (-148.46, 3.2, 1.6259),  # 5
        (41.45, d6, None),
        (71.82, 4.5, 1.7883),
        (-118.27, d8, None),
        (115.0, 3.5, 1.671),
        (73.7, d10, None),  # 10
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
lens = build(table, distance=distance)
out["m_1"] = abs(magnification(lens))
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = abs(magnification(lens))
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table)
out["f_5"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_5"] = abs(magnification(lens))
print(json.dumps(out))
