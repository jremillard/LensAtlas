"""Zoom lens, 10 elements, 29.01 to 86.85 mm, f/4 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d15, d21
    1: (2.8, 15.37, 3.0, 37.95893),
    2: (17.07, 7.0, 2.36, 50.07283),
    3: (33.75, 1.14, 1.89, 63.824248),
}


def rows(d4, d10, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (77.087, 1.8, 1.84666),  # 1
        (45.464, 0.57, None),
        (49.393, 6.68, 1.804),
        (1766.866, d4, None),
        (50.852, 1.5, 1.60311),  # 5
        (13.832, 6.29, None),
        (-42.755, 1.3, 1.804),
        (28.447, 0.58, None),
        (23.737, 3.07, 1.78472),
        (434.312, d10, None),  # 10
        (0.0, 1.0, None),
        (15.164, 3.59, 1.6516),
        (-136.567, 1.62, None),
        (-15.895, 1.5, 1.80518),
        (-90.593, d15, None),  # 15
        (-156.795, 4.5, 1.60342),
        (-15.589, 1.93, None),
        (48.033, 3.82, 1.48749),
        (-37.169, 2.79, None),
        (-11.857, 1.6, 1.834),  # 20
        (-23.68, d21, None),  # 21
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
