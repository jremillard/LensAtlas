"""Zoom lens, 11 elements, 82.8 to 193.09 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d12, d16, d20
    1: (3.56, 21.02, 0.54, 20.44, 40.093377),
    2: (37.5, 9.55, 14.02, 10.7, 41.424761),
    3: (51.31, 3.07, 12.47, 0.8, 60.061494),
}


def rows(d4, d7, d12, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (54.48, 1.8, 1.80518),  # 1
        (39.05, 0.46, None),
        (41.07, 5.0, 1.60311),
        (-2567.77, d4, None),
        (-43.61, 1.0, 1.7859),  # 5
        (35.57, 2.5, 1.80518),
        (-3509.73, d7, None),
        (286.71, 1.2, 1.84666),
        (46.34, 2.5, 1.60311),
        (574.49, 0.7, None),  # 10
        (-145.33, 3.0, 1.55333),
        (-30.25, d12, None),
        (32.53, 3.6, 1.52325),
        (-89.84, 0.67, None),
        (-49.02, 1.2, 1.80518),  # 15
        (-81.73, d16, None),
        (-204.86, 2.8, 1.84666),
        (-30.48, 1.0, None),
        (-28.03, 1.0, 1.8061),
        (40.26, d20, None),  # 20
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
