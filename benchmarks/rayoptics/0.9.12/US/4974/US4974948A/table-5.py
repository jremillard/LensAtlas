"""Zoom lens, 7 elements, 45.17 to 46.48 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11, d15
    1: (426.68, 3.26, -0.001832135),
    2: (295.93, 6.49, -0.002377722),
    3: (230.55, 9.72, -0.002683365),
}


def rows(d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (22.666, 3.5, 1.80922),  # 1
        (51.957, 0.1, None),
        (14.695, 4.0, 1.80401),
        (30.303, 1.8, 1.81265),
        (9.228, 11.87, None),  # 5
        (-9.817, 1.7, 1.81265),
        (-13.976, 0.2, None),
        (-29.496, 3.0, 1.65425),
        (-13.291, 0.1, None),
        (248.113, 2.59, 1.69979),  # 10
        (-248.113, d11, None),
        (-109.358, 2.5, 1.71615),
        (-63.411, 27.71, None),
        (0.0, 0.7, 1.51825),
        (0.0, d15, None),  # 15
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
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = abs(magnification(lens))
print(json.dumps(out))
