"""Zoom lens, 18 elements, 6.01 to 104.9 mm, f/2.88 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d12, d23, d27, d31
    1: (1.0, 26.823, 3.167, 3.59, 1.015002),
    2: (21.172, 8.838, 4.928, 13.202, 1.015709),
    3: (34.557, 1.516, 29.279, 4.227, 1.013212),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 4.768254e-05, 4.7422721e-08, -1.4909735e-08, 2.6284016e-10, -1.6274244e-12),
    16: (0.0, -0.00014609364, -6.517604e-07, -2.6701526e-08, 6.8837483e-10, -6.7312545e-12),
    22: (0.0, -8.4819509e-05, 7.0461219e-06, -2.8021729e-07, 0.0, 0.0),
    23: (0.0, -0.00010834851, 7.9727593e-06, -4.1135391e-07, 5.9542428e-09, -1.595839e-11),
    28: (0.0, 0.00057113952, -1.6328764e-06, -2.1069336e-06, 7.333709e-08, 0.0),
    29: (0.0, 0.00090842475, 1.6579325e-05, -4.3688361e-06, 1.3256343e-07, 0.0),
}  # fmt: skip


def rows(d6, d12, d23, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (49.495, 2.0, 1.84666),  # 1
        (34.901, 0.01, 1.514),
        (34.901, 5.203, 1.497),
        (-691.228, 0.1, None),
        (33.472, 3.169, 1.603),  # 5
        (69.607, d6, None),
        (53.264, 1.1, 1.7725),
        (7.836, 6.376, None),
        (-10.227, 1.0, 1.48749),
        (16.597, 0.01, 1.514),  # 10
        (16.597, 2.192, 1.84666),
        (586.276, d12, None),
        (0.0, 1.8, None),
        (9.949, 3.154, 1.48749),
        (244.38, 0.898, None),  # 15
        (18.859, 1.972, 1.7725),
        (18.032, 1.551, None),
        (38.097, 0.9, 1.8061),
        (10.0, 0.01, 1.514),
        (10.0, 3.8, 1.497),  # 20
        (-12.822, 3.653, None),
        (-10.755, 1.2, 1.53048),
        (-21.337, d23, None),
        (29.771, 2.065, 1.58144),
        (-50.21, 0.01, 1.514),  # 25
        (-50.21, 0.98, 1.84666),
        (-303.034, d27, None),
        (-25.643, 1.768, 1.53048),
        (-15.45, 1.0, None),
        (0.0, 3.5, 1.51633),  # 30
        (0.0, d31, None),  # 31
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
