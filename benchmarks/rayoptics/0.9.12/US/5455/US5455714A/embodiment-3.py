"""Zoom lens, 6 elements, 28.5 to 78.5 mm, f/4.1 to 6.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (12.0, 13.546, 8.399163),
    2: (5.25, 7.343, 26.2998),
    3: (2.0, 2.2, 57.773232),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -0.00029744, 3.5745e-06, -2.1492e-08, 7.4218e-11, -1.1266e-13),
    2: (0.0, -0.00029995, 4.2036e-06, -2.6961e-08, 1.0283e-10, -8.6537e-14),
    7: (0.0, -3.5065e-05, -3.8185e-07, 1.4771e-08, -6.5331e-12, -1.7435e-12),
    8: (0.0, 1.5999e-05, -6.9678e-07, 2.2552e-08, -2.7314e-11, -2.9684e-12),
    10: (0.0, 0.00011498, -3.9348e-08, 5.5384e-08, -6.5697e-10, 1.8701e-12),
    11: (0.0, 0.00010556, 6.0116e-07, 8.1346e-09, 4.3543e-10, -4.3959e-12),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-252.01, 1.4, 1.7545),  # 1
        (31.662, 1.0, None),
        (23.99, 2.2, 1.84666),
        (31.545, d4, None),
        (16.428, 1.8, 1.8335),  # 5
        (11.919, 1.0, None),
        (13.564, 4.7, 1.5817),
        (-22.068, 1.0, None),
        (0.0, d9, None),
        (-28.125, 2.8, 1.84666),  # 10
        (-20.904, 3.3, None),
        (-15.831, 1.1, 1.67),
        (397.919, d13, None),  # 13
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
