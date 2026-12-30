"""Zoom lens, 10 elements, 1 to 24.84 mm, f/1.65 to 2.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d17, d19
    1: (0.3137, 9.9396, 2.7096, 2.2523, 0.2999331),
    2: (8.7019, 1.5513, 1.3949, 3.567, 0.3000445),
    3: (9.7988, 0.4544, 3.0259, 1.9487, 0.2999543),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 0.0011657, 0.00020356, -4.4165e-05, 0.0),
    14: (0.0, -0.0041693, 0.00042124, -0.00029889, 5.704e-05),
}  # fmt: skip


def rows(d5, d10, d13, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (20.5891, 0.4131, 1.84666),  # 1
        (10.2009, 1.8002, 1.48749),
        (-45.1884, 0.0826, None),
        (8.917, 1.0794, 1.7725),
        (25.1976, d5, None),  # 5
        (20.4571, 0.2479, 1.834),
        (1.862, 1.0558, None),
        (-4.5386, 0.3841, 1.5168),
        (2.5039, 0.7313, 1.84666),
        (11.4055, d10, None),  # 10
        (5.7775, 0.6146, 1.58313),
        (-33.051, 0.7023, None),
        (0.0, d13, None),
        (4.1314, 0.6826, 1.6935),
        (-11.9694, 0.3871, 1.84666),  # 15
        (2.6654, 0.943, 1.62004),
        (-4.5191, d17, None),
        (0.0, 0.9672, 1.5168),
        (0.0, d19, None),  # 19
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
