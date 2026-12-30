"""Zoom lens, 6 elements, 6.15 to 11.7 mm, f/2.88 to 3.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (11.9, 7.0, 0.9364119),
    2: (5.68, 9.21, 0.9378843),
    3: (2.41, 11.42, 0.9390616),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.53353, 0.002352, -5.95169e-05, 1.51868e-06, -1.98968e-08),
    6: (-0.111463, -2.32037e-05, -1.813608e-05, -6.5667e-06, 3.46007e-07),
    9: (0.0, 0.00255172, 0.000335101, -0.000101723, 1.13252e-05),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (165.919, 1.2, 1.80238),  # 1
        (4.64, 1.77, None),
        (8.644, 1.6, 1.84666),
        (28.423, d4, None),
        (0.0, 0.7, None),  # 5
        (4.678, 2.0, 1.7433),
        (-23.27, 0.2, None),
        (50.188, 0.7, 1.83243),
        (4.903, 2.23, None),
        (-21.808, 1.3, 1.48749),  # 10
        (-6.667, d11, None),
        (0.0, 2.5, 1.51633),
        (0.0, d13, None),  # 13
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
