"""Zoom lens, 10 elements, 31.8 to 50 mm, f/4.8 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d19
    1: (297.11, 47.4, 40.889763),
    2: (329.841, 2.5, 53.058807),
}


def rows(d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (138.453, 4.7, 1.72916),  # 1
        (-586.153, 3.5, None),
        (231.351, 2.0, 1.8061),
        (57.901, 5.55, None),
        (125.015, 2.0, 1.8061),  # 5
        (32.615, 8.29, None),
        (37.023, 4.5, 1.80518),
        (65.481, d8, None),
        (23.846, 2.7, 1.8061),
        (69.437, 0.1, None),  # 10
        (17.262, 2.7, 1.7859),
        (57.94, 1.24, None),
        (783.996, 1.33, 1.7552),
        (13.093, 5.85, None),
        (-81.149, 1.2, 1.74077),  # 15
        (124.36, 3.0, 1.72916),
        (-41.7, 0.2, None),
        (-159.466, 2.5, 1.8061),
        (-47.81, d19, None),  # 19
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = abs(magnification(lens))
print(json.dumps(out))
