"""Zoom lens, 11 elements, 28.8 to 101.9 mm, f/4.3 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d9, d15, d21
    1: (1.64, 12.14, 2.84, 7.97, 8.24568),
    2: (2.31, 7.86, 5.39, 3.28, 26.889186),
    3: (1.61, 0.86, 10.1, 0.79, 53.303017),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (4.42453, -0.000128975, -1.15371e-06, -1.2401e-08),
    14: (1.27475, 1.2042e-05, 3.42533e-07, -1.1364e-10),
}  # fmt: skip


def rows(d2, d5, d9, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (1305.921, 2.5, 1.620041),  # 1
        (-60.453, d2, None),
        (-34.199, 1.2, 1.772499),
        (34.454, 2.5, 1.84666),
        (135.863, d5, None),  # 5
        (18.596, 1.0, 1.84666),
        (12.708, 3.7, 1.48749),
        (-30.454, 0.8, None),
        (0.0, d9, None),
        (-24.367, 1.0, 1.805181),  # 10
        (-46.096, 0.28, None),
        (-27.205, 6.16, 1.568832),
        (-11.621, 0.3, None),
        (-20.149, 2.4, 1.583126),
        (-14.006, d15, None),  # 15
        (-33.298, 2.8, 1.761821),
        (-18.088, 0.43, None),
        (-30.265, 1.3, 1.804),
        (-197.975, 4.54, None),
        (-14.487, 1.5, 1.712995),  # 20
        (215.82, d21, None),  # 21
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
