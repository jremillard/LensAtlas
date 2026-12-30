"""Telephoto lens, 8 elements, 100 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d6, d11, d14
    1: (1e10, 1.67, 14.99, 9.99, 44.708683),
    2: (890.893682, 0.24, 16.41, 0.32, 54.420847),
}


def rows(d2, d6, d11, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (47.604, 6.66, 1.589),  # 1
        (-1112.252, d2, None),
        (34.355, 7.77, 1.497),
        (3149.161, 0.06, None),
        (0.0, 2.22, 1.785),  # 5
        (72.824, d6, None),
        (991.259, 1.39, 1.772),
        (22.317, 6.11, None),
        (-31.786, 4.44, 1.806),
        (-13.67, 1.39, 1.772),  # 10
        (-36.997, d11, None),
        (52.449, 1.39, 1.728),
        (28.378, 3.33, 1.772),
        (-376.983, d14, None),  # 14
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
