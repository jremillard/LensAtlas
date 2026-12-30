"""Zoom lens, 7 elements, 28.388 to 54.876 mm, f/4 to 7.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (12.6392, 6.736872),
    2: (6.7872, 20.561121),
    3: (3.0198, 37.764869),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.602e-07, 2.475e-08, 1.399e-10, 9.289e-14),
    2: (7.823, 2.947e-05, -7.058e-08, 3.026e-09, -6.801e-11),
    11: (-0.4726, 2.817e-05, 3.224e-07, -4.034e-09, 4.582e-11),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-76.5278, 1.507, 1.7424),  # 1
        (40.2179, 3.0139, None),
        (25.7127, 3.3907, 1.66755),
        (-29.2007, 1.0046, None),
        (-12.1866, 1.507, 1.80384),  # 5
        (18.278, 3.3907, 1.57501),
        (-14.0414, 0.2512, None),
        (42.8368, 2.7628, 1.5186),
        (-16.1793, 1.5463, None),
        (0.0, d10, None),  # 10
        (-27.9881, 3.0139, 1.7424),
        (-20.3641, 5.2744, None),
        (-10.6593, 1.507, 1.67003),
        (-60.2907, d14, None),  # 14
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
