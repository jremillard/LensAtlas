"""Zoom lens, 7 elements, 1 to 2.97 mm, f/2.85 to 5.33. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d9, d15, d17
    1: (2.7, 1.99, 0.53, 1.098881),
    2: (0.48, 0.57, 1.86, 1.090709),
    3: (0.42, 0.28, 2.24, 1.087824),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.145983, -0.0679192, -0.0253234, -0.00273981, -0.000331441),
}  # fmt: skip


def rows(d8, d9, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (77.194, 0.4, 1.84666),  # 1
        (-12.262, 0.08, None),
        (10.325, 0.27, 1.772499),
        (1.805, 0.31, None),
        (3.038, 0.21, 1.693501),  # 5
        (1.325, 0.46, None),
        (1.517, 0.4, 1.698947),
        (2.208, d8, None),
        (0.0, d9, None),
        (1.334, 0.64, 1.583126),  # 10
        (-4.412, 0.08, None),
        (8.019, 0.32, 1.84666),
        (1.314, 0.14, None),
        (4.223, 0.4, 1.834),
        (-4.136, d15, None),  # 15
        (0.0, 0.82, 1.51633),
        (0.0, d17, None),  # 17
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
