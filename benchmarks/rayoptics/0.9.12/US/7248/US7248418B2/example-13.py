"""Zoom lens, 6 elements, 5.97 to 10.97 mm, f/3.5 to 5.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (4.36, 2.58, 1.0, 0.609334),
    2: (2.42, 1.1, 4.43, 0.587569),
    3: (0.48, 0.47, 6.99, 0.619823),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1925.85, -0.000432227, 9.20184e-05, -1.02091e-05, 8.78649e-07),
    6: (-24.7387, -0.000774285, -0.000221213, 3.51954e-05, -8.81065e-06),
    7: (-2.6821, -0.00263207, -9.83717e-05, 3.02356e-05, -5.93077e-06),
    11: (4.99059, 0.00483772, 0.000102007, -9.44702e-05, 2.939e-05),
    12: (26852.1, -0.000591408, -0.000115506, -0.000103795, -9.30555e-06),
    13: (1.98556, -0.00457464, -3.9236e-05, -9.4259e-05, -1.31748e-05),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (209.202, 0.7, 1.696797),  # 1
        (5.287, 3.5, None),
        (9.454, 1.8, 1.49171),
        (-100.183, d4, None),
        (0.0, 0.7, None),  # 5
        (10.729, 1.7, 1.49171),
        (-6.37, 0.15, None),
        (14.561, 3.76, 1.84666),
        (3.803, 0.4, None),
        (4.806, 1.8, 1.49171),  # 10
        (-5.655, d11, None),
        (-348.275, 0.8, 1.583126),
        (4.505, d13, None),
        (0.0, 0.6, 1.51633),
        (0.0, d15, None),  # 15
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
