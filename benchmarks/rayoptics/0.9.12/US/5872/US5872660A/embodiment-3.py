"""Zoom lens, 5 elements, 6.2 to 17.5 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (11.948, 3.0, 0.072855),
    2: (5.714, 5.704, 0.070367),
    3: (0.9, 11.644, 0.064579),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -0.00043587, 8.4194e-06, 3.9179e-07, 3.4054e-09, 1.4021e-11),
    4: (0.0, -0.001237, -1.8644e-05, -5.6261e-07, -7.9166e-09, -2.3214e-11),
    8: (0.0, 0.0056124, 0.0002486, 1.9115e-05, 2.2904e-08, 3.331e-10),
    9: (0.0, 0.0064424, 0.00035386, 4.4117e-05, 3.9756e-08, 3.4076e-10),
    13: (0.0, -0.00024105, -1.8396e-07, -2.4052e-09, -4.1534e-13, -6.989e-14),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (15.113, 0.6, 1.6172),  # 1
        (3.892, 1.8, None),
        (10.951, 1.5, 1.84666),
        (16.583, d4, None),
        (0.0, 0.8, None),  # 5
        (3.979, 2.2, 1.618),
        (-56.02, 1.4, None),
        (-3.873, 1.0, 1.8335),
        (-6.534, d9, None),
        (0.0, 4.3, 1.5168),  # 10
        (0.0, 2.8, None),
        (0.0, 1.2, 1.58913),
        (-14.546, d13, None),  # 13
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
