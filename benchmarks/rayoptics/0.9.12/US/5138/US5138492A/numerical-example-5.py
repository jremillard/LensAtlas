"""Video lens, 11 elements, 1 to 5.7 mm, f/2 to 2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d21
    1: (0.17, 1.85, 0.89, 0.6007436),
    2: (1.32, 0.7, 0.41, 1.082493),
    3: (1.82, 0.2, 0.89, 0.5941515),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (9.3049, 0.1488, 1.80518),  # 1
        (2.783, 0.6116, 1.60311),
        (-12.9949, 0.0331, None),
        (2.3031, 0.3636, 1.804),
        (6.6979, d5, None),  # 5
        (8.9137, 0.0826, 1.883),
        (0.7458, 0.3636, None),
        (-1.1326, 0.0826, 1.51742),
        (1.1326, 0.2645, 1.80518),
        (-9.6896, d10, None),  # 10
        (0.0, 0.16, None),
        (2.1786, 0.3802, 1.60311),
        (-4.2399, d13, None),
        (12.5128, 0.0992, 1.84666),
        (1.8552, 0.0331, None),  # 15
        (2.235, 0.3967, 1.51633),
        (-1.9166, 0.0331, None),
        (3.2984, 0.2975, 1.48749),
        (-165.2843, 0.8264, None),
        (0.0, 0.9256, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
