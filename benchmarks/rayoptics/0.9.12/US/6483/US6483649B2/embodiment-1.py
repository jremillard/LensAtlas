"""Zoom lens, 11 elements, 102.5 to 290 mm, f/4.8 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d21
    1: (15.326, 21.97, 48.811926),
    2: (38.518, 14.541, 56.238641),
    3: (59.068, 1.904, 68.876799),
}


def rows(d6, d11, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (156.5, 5.41, 1.48749),  # 1
        (-288.139, 0.15, None),
        (81.063, 1.9, 1.80518),
        (56.405, 0.15, None),
        (57.15, 6.33, 1.48749),  # 5
        (205.0, d6, None),
        (540.0, 1.4, 1.744),
        (18.14, 5.2, 1.80518),
        (57.15, 2.68, None),
        (-52.78, 1.3, 1.804),  # 10
        (149.38, d11, None),
        (0.0, 0.75, None),
        (76.53, 3.73, 1.6516),
        (-76.53, 0.1, None),
        (36.45, 5.44, 1.51633),  # 15
        (-54.532, 1.3, 1.84666),
        (784.0, 42.48, None),
        (66.762, 2.5, 1.78472),
        (-334.41, 3.93, None),
        (-30.621, 1.2, 1.804),  # 20
        (-224.4, d21, None),  # 21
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
