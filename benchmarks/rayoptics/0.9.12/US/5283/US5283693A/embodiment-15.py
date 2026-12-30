"""Zoom lens, 4 elements, 28.8 to 68 mm, f/4.6 to 5.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (29.539, 44.337724),
    2: (14.374, 58.012251),
    3: (4.5, 79.03503),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 3.3276e-05, -1.9694e-07, 1.526e-09, -5.8766e-12, 1.2668e-13),
    3: (0.0, -8.4991e-05, -5.315e-08, -1.3513e-09, -1.6397e-11, -4.1724e-14),
    4: (0.0, -8.0574e-05, 6.7922e-08, -3.316e-09, 4.6362e-12, 1.9192e-14),
    5: (0.0, -1.9862e-05, 1.6795e-08, -1.7729e-09, 1.3814e-11, -4.3712e-14),
    7: (0.0, 9.3072e-05, 1.3889e-07, -7.1039e-10, 1.2866e-12, -5.9931e-14),
    8: (0.0, 0.00010078, 2.2393e-07, 1.451e-09, -3.0917e-12, -9.2735e-14),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (194.901, 1.518, 1.7425),  # 1
        (15.946, 5.827, None),
        (46.922, 4.212, 1.75),
        (249.931, d4, None),
        (18.821, 6.974, 1.5817),  # 5
        (-48.147, 5.456, None),
        (-28.38, 5.821, 1.8335),
        (-63.341, d8, None),  # 8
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
