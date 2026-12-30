"""Zoom lens, 15 elements, 10.46 to 57.92 mm, f/1.2 to 1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.52  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d28
    1: (2.816, 22.888, 16.549, 4.025, 7.369013),
    2: (22.771, 2.932, 2.493, 18.081, 7.37224),
}


def rows(d5, d10, d11, d16, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (176.89, 2.3, 1.80518),  # 1
        (48.64, 8.2, 1.51633),
        (-85.44, 0.15, None),
        (32.26, 4.1, 1.63854),
        (97.78, d5, None),  # 5
        (-118.54, 1.2, 1.7859),
        (17.62, 3.8, None),
        (-25.15, 1.1, 1.60311),
        (20.77, 3.6, 1.84666),
        (334.24, d10, None),  # 10
        (0.0, d11, None),
        (146.27, 4.1, 1.65844),
        (-29.62, 0.15, None),
        (35.85, 6.0, 1.65844),
        (-25.88, 1.3, 1.84666),  # 15
        (-173.81, d16, None),
        (-19.86, 1.2, 1.51633),
        (117.72, 7.6, None),
        (102.99, 4.6, 1.65844),
        (-27.17, 3.08, None),  # 20
        (110.25, 1.2, 1.84666),
        (19.4, 3.4, None),
        (-1604.82, 3.4, 1.62299),
        (-29.39, 0.15, None),
        (20.64, 5.4, 1.62299),  # 25
        (-425.86, 2.0, None),
        (0.0, 5.5, 1.51633),
        (0.0, d28, None),  # 28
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
