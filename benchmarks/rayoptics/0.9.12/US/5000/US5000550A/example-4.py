"""Zoom lens, 16 elements, 20.6 to 34.1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d14, d20, d29
    1: (17.33, 2.16, 5.9, 40.370838),
    2: (6.8, 4.64, 3.42, 45.633307),
    3: (0.75, 7.12, 0.94, 50.918019),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 6.21293e-06, -3.58078e-10, 1.24853e-13, 4.24724e-15),
}  # fmt: skip


def rows(d9, d14, d20, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (62.0, 2.2, 1.7725),  # 1
        (19.897, 10.3, None),
        (-432.725, 3.5, 1.61293),
        (-77.22, 3.0, None),
        (-49.998, 1.6, 1.883),  # 5
        (40.293, 2.7, 1.80518),
        (56.743, 1.0, None),
        (53.191, 3.3, 1.76182),
        (-178.582, d9, None),
        (74.118, 1.2, 1.84666),  # 10
        (25.878, 4.65, 1.6516),
        (-48.431, 0.15, None),
        (26.061, 3.14, 1.6516),
        (119.068, d14, None),
        (0.0, 1.5, None),  # 15
        (-61.291, 1.1, 1.816),
        (48.345, 2.15, None),
        (-43.67, 1.1, 1.6968),
        (26.698, 4.1, 1.80518),
        (-63.63, d20, None),  # 20
        (115.728, 3.0, 1.51633),
        (-347.512, 0.48, None),
        (68.058, 2.0, 1.76182),
        (40.613, 1.93, None),
        (474.345, 3.8, 1.6968),  # 25
        (-35.094, 0.2, None),
        (245.824, 7.5, 1.6516),
        (-19.189, 1.4, 1.84666),
        (-60.532, d29, None),  # 29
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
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
