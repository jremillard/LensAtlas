"""Endoscope objective with two focal lengths for a close look, 1.28 to 1.89 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.064  # no value depends on it

POSITIONS = {  # object distance, d2, d8, d11
    1: (10.0, 1.92, 1.26, 0.05),
    2: (2.5, 1.18, 3.42, 0.05),
}


def rows(d2, d8, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.3, 1.883),  # 1
        (1.138, d2, None),
        (0.0, 0.06, None),
        (5.481, 0.8, 1.83481),
        (-2.31, 1.13, None),  # 5
        (9.115, 0.3, 1.84666),
        (1.338, 1.31, 1.58913),
        (-2.479, d8, None),
        (0.0, 1.0, 1.51633),
        (0.0, 0.3, 1.53113),  # 10
        (0.0, d11, None),  # 11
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
out["m_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
