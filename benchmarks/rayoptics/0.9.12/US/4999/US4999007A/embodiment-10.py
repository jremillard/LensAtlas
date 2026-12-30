"""Zoom lens, 5 elements, 5.5 to 11 mm, f/2.8 to 2.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.28  # no value depends on it

POSITIONS = {  # d2, d4, d5, d11
    1: (37.671, 3.164, 4.457, 12.684413),
    2: (19.149, 2.633, 3.179, 13.962625),
    3: (4.634, 1.319, 1.332, 15.810379),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 2.7239e-05, -2.4124e-08, 7.1417e-11),
    11: (0.0, 0.00023588, 5.2892e-06, -2.7177e-07),
}  # fmt: skip


def rows(d2, d4, d5, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (50.441, 1.0, 1.6968),  # 1
        (13.2267, d2, None),
        (12.9067, 1.7672, 1.74077),
        (43.5215, d4, None),
        (0.0, d5, None),  # 5
        (-4.6067, 0.6133, 1.7847),
        (29.0953, 0.3, None),
        (85.3979, 1.2814, 1.7865),
        (-8.4203, 0.0007, None),
        (115.2802, 1.4593, 1.7865),  # 10
        (-7.3823, d11, None),  # 11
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
