"""Zoom projection lens, 13 elements, 15.93 to 30.83 mm, f/2.29 to 3.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d9, d13, d22, d26
    1: (5.64, 26.76, 34.0, 0.500185),
    2: (4.43, 11.7, 44.22, 0.4823099),
    3: (3.65, 0.79, 58.4, 0.469487),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.790723, 3.97214e-05, -8.79892e-08, 1.39367e-09, -8.90309e-12, 3.06751e-14),
    17: (0.0, 1.87114e-05, 9.86568e-09, -6.26827e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d13, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (52.34, 2.0, 1.8061),  # 1
        (14.592, 5.72, None),
        (-33.047, 1.4, 1.8042),
        (32.402, 6.2, 1.54814),
        (-16.366, 0.8, None),  # 5
        (-14.076, 1.41, 1.8042),
        (-46.537, 0.2, None),
        (723.466, 3.1, 1.84666),
        (-36.35, d9, None),
        (-15.385, 1.4, 1.8042),  # 10
        (-23.228, 0.2, None),
        (-186.658, 3.03, 1.48749),
        (-29.045, d13, None),
        (28.336, 5.52, 1.56907),
        (-66.907, 8.99, None),  # 15
        (-31.9, 2.0, 1.80486),
        (-60.7, 8.89, None),
        (-255.461, 3.38, 1.69895),
        (-30.513, 0.21, None),
        (333.183, 1.22, 1.8061),  # 20
        (18.506, 6.65, 1.497),
        (-55.155, d22, None),
        (-100.0, 3.0, 1.8061),
        (-44.0, 0.66, None),
        (0.0, 3.0, 1.48745),  # 25
        (0.0, d26, None),  # 26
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
