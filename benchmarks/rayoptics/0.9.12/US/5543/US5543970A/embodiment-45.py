"""Zoom lens, 7 elements, 6.7 to 37.9 mm, f/2.06 to 2.423. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d8, d9, d12, d14, d16
    1: (17.928, 1.0, 3.5, 0.4, 5.5, 0.2004128),
    2: (9.872, 9.056, 3.106, 2.794, 3.5, 0.1998405),
    3: (1.0, 17.928, 4.047, 3.853, 1.5, 0.1988236),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 6.1295e-06, 1.2707e-07, -4.6281e-09, 6.3589e-11, -3.1068e-13),
    7: (0.0, -0.00019167, -1.1732e-05, 1.081e-07, 5.8508e-09, -5.7012e-10),
    8: (0.0, -0.00035635, 1.1166e-06, -4.8848e-07, -1.7449e-08, 5.5823e-11),
    10: (0.0, -0.00040851, -1.5122e-05, 7.1923e-08, -1.3398e-08, -3.7093e-10),
    12: (0.0, 0.0005219, -1.2879e-05, -1.2505e-07, -5.6795e-10, 9.1969e-11),
}  # fmt: skip


def rows(d4, d8, d9, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (19.265, 1.1, 1.84666),  # 1
        (13.944, 1.05, None),
        (14.53, 5.0, 1.6968),
        (526.244, d4, None),
        (-106.664, 0.9, 1.85),  # 5
        (6.604, 3.1, None),
        (-86.979, 2.7, 1.84666),
        (-16.957, d8, None),
        (0.0, d9, None),
        (10.933, 1.1, 1.8335),  # 10
        (7.304, 5.5, 1.60311),
        (-6.733, d12, None),
        (100.0, 0.9, 1.7725),
        (8.771, d14, None),
        (0.0, 5.5, 1.5168),  # 15
        (0.0, d16, None),  # 16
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
