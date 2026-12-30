"""Zoom lens, 8 elements, 11.001 to 36.991 mm, f/1.868 to 5.344. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.55  # no value depends on it

POSITIONS = {  # d4, d11, d14, d16, d21
    1: (26.354, 0.7, 4.682, 5.083, 0.02468),
    2: (10.549, 2.334, 10.53, 4.77, 0.021364),
    3: (2.743, 2.2, 26.92, 3.412, -0.021095),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.33658e-05, 2.99644e-07, -1.30761e-09, 2.24873e-12),
    2: (0.0, -4.26426e-05, 1.89583e-07, 5.93809e-11, -4.16583e-12),
    5: (0.0, -5.76019e-05, 1.07946e-07, -1.02566e-08, 1.59268e-10),
    6: (0.0, -3.27108e-06, 3.73169e-07, -5.67274e-09, 1.45302e-10),
    13: (0.0, -0.000404314, 2.17415e-06, 2.12322e-07, -5.80455e-09),
    14: (0.0, -0.000624948, 8.63458e-06, -4.88741e-07, 1.39341e-08),
    15: (0.0, 2.74349e-05, -7.95024e-07, 2.11429e-09, 5.78434e-11),
    16: (0.0, 6.79183e-05, -1.70419e-06, 1.00861e-08, 4.19559e-11),
}  # fmt: skip


def rows(d4, d11, d14, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (-110.6651, 0.5, 1.851348),  # 1
        (15.3496, 4.03, None),
        (23.2119, 2.071, 2.0027),
        (45.0018, d4, None),
        (11.6328, 3.15, 1.77376),  # 5
        (89.5151, 0.114, None),
        (18.0274, 3.77, 1.83481),
        (-35.8276, 0.86, 1.74901),
        (7.0945, 2.099, None),
        (14.8808, 2.5, 1.536),  # 10
        (-69.3404, d11, None),
        (0.0, 0.0, None),
        (15.9495, 2.256, 1.592014),
        (8.598, d14, None),
        (39.6727, 3.5, 1.592014),  # 15
        (-27.3308, d16, None),
        (0.0, 0.3, 1.516798),
        (0.0, 0.15, None),
        (0.0, 0.5, 1.556708),
        (0.0, 1.0, None),  # 20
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
