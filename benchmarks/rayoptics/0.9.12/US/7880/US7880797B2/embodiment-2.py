"""Camera lens, 13 elements, 60.05 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10
    1: (1e10, 1.738),
    2: (605.5, 7.448),
    3: (125.5, 30.292),
}


def rows(d10):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (-487.139, 1.419, 1.83481),  # 1
        (29.473, 12.83, None),
        (53.775, 3.8, 1.834),
        (-73.478, 20.04, None),
        (0.0, 9.0, None),  # 5
        (-28.607, 1.29, 1.84666),
        (64.741, 11.0, 1.48749),
        (-30.535, 0.2, None),
        (410.431, 3.357, 1.90366),
        (-53.519, d10, None),  # 10
        (27.456, 4.073, 1.90366),
        (0.0, 0.9, 1.78472),
        (25.0, 5.3, None),
        (85.165, 1.2, 1.883),
        (21.152, 7.5, 1.62004),  # 15
        (-98.126, 1.839, None),
        (179.755, 3.537, 1.71736),
        (-35.462, 1.2, 1.883),
        (165.604, 1.144, None),
        (-113.231, 1.2, 1.90366),  # 20
        (113.231, 0.324, None),
        (47.726, 3.005, 1.497),
        (156.071, 48.156, None),  # 23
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
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
print(json.dumps(out))
