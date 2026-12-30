"""Zoom lens, 10 elements, 39.29 to 164.905 mm, f/4.95 to 12.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d18
    1: (3.4214, 14.55169, 8.39751),
    2: (12.38821, 7.39524, 31.47837),
    3: (16.45077, 3.27562, 78.2821),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.708, 4.9153e-05, -1.4374e-08, 8.6252e-11, 9.4428e-11),
    14: (-10.9468, -7.3774e-05, 2.4231e-06, -1.4086e-08, 1.2143e-10),
}  # fmt: skip


def rows(d4, d13, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-46.4813, 1.5, 1.84666),  # 1
        (-72.0162, 0.15, None),
        (23.9772, 3.8, 1.497),
        (-290.6726, d4, None),
        (-21.2421, 1.45, 1.834),  # 5
        (11.5296, 3.55, 1.72825),
        (96.4682, 0.12, None),
        (19.4334, 3.8916, 1.80809),
        (15.9101, 3.0, 1.51742),
        (-63.2316, 0.15, None),  # 10
        (28.6858, 2.45, 1.51633),
        (-20.4382, 0.5, None),
        (0.0, d13, None),
        (-19.3623, 0.15, 1.52288),
        (-28.3069, 2.3, 1.80809),  # 15
        (-18.3891, 3.2463, None),
        (-9.7, 1.6, 1.72916),
        (-59.3087, d18, None),  # 18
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
