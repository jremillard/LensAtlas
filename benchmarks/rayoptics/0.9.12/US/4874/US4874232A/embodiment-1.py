"""Zoom lens, 6 elements, 10 to 15.45 mm, f/3.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.5  # no value depends on it

POSITIONS = {  # d7, d9, d13, d22
    1: (0.602, 0.547, 1.827, 2.28447),
    2: (0.465, 1.307, 1.203, 2.28469),
    3: (0.602, 1.936, 0.438, 2.28245),
}


def rows(d7, d9, d13, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.1641, None),  # 1
        (0.0, 0.5469, 1.51633),
        (0.0, 1.9141, None),
        (0.0, 0.5469, 1.51633),
        (0.0, 1.7501, None),  # 5
        (0.0, 4.9221, 1.79952),
        (0.0, d7, None),
        (4.939, 1.679, 1.51633),
        (13.8556, d9, None),
        (0.0, 4.0798, 1.54869),  # 10
        (0.0, 0.6563, None),
        (-4.7137, 0.4375, 1.883),
        (9.2885, d13, None),
        (0.0, 1.6407, 1.6968),
        (-5.5242, 0.1094, None),  # 15
        (16.6803, 1.3672, 1.51633),
        (-146.5059, 0.1094, None),
        (5.3787, 2.1876, 1.6968),
        (0.0, 0.5305, 1.84666),
        (9.5165, 1.2032, None),  # 20
        (0.0, 3.5548, 1.54869),
        (0.0, d22, None),  # 22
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
