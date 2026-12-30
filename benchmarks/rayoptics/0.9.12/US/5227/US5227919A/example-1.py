"""Zoom lens, 11 elements, 137.02 to 259.9 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d20
    1: (4.17, 41.64, 185.861488),
    2: (14.48, 24.16, 193.027963),
    3: (21.36, 2.97, 207.301441),
}


def rows(d5, d10, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (184.25, 3.4, 1.81265),  # 1
        (86.361, 10.25, 1.51825),
        (-195.381, 0.2, None),
        (78.888, 6.5, 1.51825),
        (692.328, d5, None),  # 5
        (752.975, 2.2, 1.71615),
        (59.192, 6.43, None),
        (-69.334, 2.2, 1.79012),
        (45.686, 6.6, 1.85501),
        (78144.312, d10, None),  # 10
        (123.329, 3.25, 1.69979),
        (609.155, 0.2, None),
        (66.276, 4.15, 1.71615),
        (176.08, 12.1, None),
        (-96.387, 12.0, 1.73429),  # 15
        (96.389, 2.77, None),
        (-1095.148, 6.7, 1.71615),
        (-95.311, 0.2, None),
        (279.687, 4.75, 1.71615),
        (-124.272, d20, None),  # 20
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
