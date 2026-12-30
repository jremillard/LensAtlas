"""Zoom eyepiece, 8 elements, 60.6 to 25.7 mm, f/3.8 to 1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d15
    1: (22.76, 2.0, 35.929259),
    2: (4.72, 20.04, 33.546572),
}


def rows(d2, d6, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (35.662, 3.7, 1.60311),  # 1
        (379.4, d2, None),
        (-238.662, 1.5, 1.804),
        (35.885, 3.72, None),
        (-23.956, 1.5, 1.49176),  # 5
        (0.0, d6, None),
        (132.519, 3.5, 1.49176),
        (-92.684, 0.2, None),
        (96.933, 7.0, 1.6516),
        (-80.683, 0.2, None),  # 10
        (524.14, 3.5, 1.80518),
        (46.07, 11.0, 1.6516),
        (-53.018, 0.2, None),
        (102.35, 6.0, 1.48749),
        (-87.1, d15, None),  # 15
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
