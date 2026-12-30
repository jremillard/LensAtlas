"""Zoom lens, 10 elements, 29.11 to 78.23 mm, f/3.28 to 7.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d19
    1: (11.49, 9.11, 9.536035),
    2: (6.33, 4.92, 24.5704),
    3: (0.6, 3.2, 44.1351),
}

ASPHERES = {  # surface: K, A4, A6
    10: (-0.092291, 6.04108e-05, 2.56893e-07),
    14: (-0.927832, 5.82285e-05, 4.62679e-07),
}  # fmt: skip


def rows(d6, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-51.613, 1.0, 1.7859),  # 1
        (66.558, 0.5, None),
        (32.12, 1.0, 1.7859),
        (16.301, 1.5, None),
        (19.591, 4.4, 1.74),  # 5
        (76.239, d6, None),
        (22.814, 2.5, 1.72),
        (82.056, 1.0, None),
        (32.032, 1.5, 1.492),
        (164.67, 1.0, None),  # 10
        (153.311, 1.2, 1.72825),
        (13.08, 7.5, 1.51633),
        (-17.476, d13, None),
        (-26.859, 1.5, 1.492),
        (-31.152, 0.8, None),  # 15
        (141.259, 5.0, 1.84666),
        (-49.3, 3.19, None),
        (-12.017, 1.2, 1.7725),
        (161.942, d19, None),  # 19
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
