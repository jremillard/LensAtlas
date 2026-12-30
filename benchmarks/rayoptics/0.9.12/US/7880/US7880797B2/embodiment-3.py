"""Camera lens, 14 elements, 59.83 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10
    1: (1e10, 1.7),
    2: (603.2, 7.512),
    3: (125.0, 30.764),
}


def rows(d10):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (-427.297, 1.419, 1.83481),  # 1
        (29.73, 12.098, None),
        (49.823, 3.829, 1.834),
        (-76.827, 19.998, None),
        (0.0, 9.0, None),  # 5
        (-25.84, 1.29, 1.84666),
        (63.853, 11.0, 1.48749),
        (-29.534, 0.2, None),
        (378.417, 3.492, 1.90366),
        (-50.4, d10, None),  # 10
        (28.217, 4.053, 1.90366),
        (-895.027, 0.9, 1.78472),
        (25.475, 5.3, None),
        (84.906, 1.0, 1.883),
        (21.867, 7.5, 1.62004),  # 15
        (-37.274, 1.0, 1.72342),
        (-80.621, 0.2, None),
        (56.873, 3.741, 1.69895),
        (-49.738, 1.2, 1.883),
        (57.058, 1.688, None),  # 20
        (-104.803, 1.2, 1.90366),
        (104.803, 0.302, None),
        (46.876, 3.215, 1.497),
        (288.8, 47.811, None),  # 24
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
