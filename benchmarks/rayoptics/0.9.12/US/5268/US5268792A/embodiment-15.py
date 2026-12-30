"""Compact zoom lens for 35 mm film, f = 36.2 to 53 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d8, d10
    1: (7.193, 23.607, 4.1),
    2: (3.896, 19.716, 18.94),
    3: (5.393, 21.479, 11.079),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    9: (0.0, -1.767e-05, -8.812e-08, -1.331e-09, 1.097e-11, -1.726e-13, 1.309e-15),
}  # fmt: skip


def rows(d2, d8, d10):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-21.86, 1.3, 1.77621),  # 1
        (-231.77, d2, None),
        (-4330.81, 2.7, 1.51978),
        (-21.296, 0.2, None),
        (18.105, 3.4, 1.57125),  # 5
        (-20.362, 1.0, 1.7231),
        (-259.226, 1.0, None),
        (0.0, d8, None),
        (-10.849, 1.6, 1.49354),
        (-21.349, d10, None),  # 10
        (0.0, 6.898, None),  # 11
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
