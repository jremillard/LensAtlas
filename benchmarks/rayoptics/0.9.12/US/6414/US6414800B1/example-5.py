"""Zoom lens for video cameras, 13 elements, 1 to 7.81 mm, f/2.85 to 2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d12, d20, d27
    1: (0.16, 3.18, 1.16, 1.088413),
    2: (2.43, 0.91, 0.47, 1.784445),
    3: (3.07, 0.28, 0.82, 1.430607),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-6.07678, 0.0200357, -0.00848873, -0.00808599, 0.021796),
    22: (-1.44735, -0.0134928, -0.000781104, -0.0022569, 0.001088),
}  # fmt: skip


def rows(d5, d12, d20, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (6.642, 0.24, 1.84666),  # 1
        (3.912, 1.07, 1.48749),
        (-64.78, 0.03, None),
        (3.609, 0.62, 1.696797),
        (11.991, d5, None),  # 5
        (7.995, 0.14, 1.804),
        (0.969, 0.56, None),
        (-3.157, 0.12, 1.719995),
        (5.381, 0.09, None),
        (2.037, 0.37, 1.84666),  # 10
        (-16.452, 0.11, 1.772499),
        (4.155, d12, None),
        (0.0, 0.26, None),
        (2.779, 0.34, 1.583126),
        (22.034, 0.17, None),  # 15
        (4.793, 0.12, 1.84666),
        (3.121, 0.09, None),
        (7.723, 0.26, 1.48749),
        (-4.374, 0.25, None),
        (0.0, d20, None),  # 20
        (-3.966, 0.26, 1.583126),
        (-2.298, 0.03, None),
        (2.639, 0.43, 1.48749),
        (-2.266, 0.1, 1.84666),
        (-6.644, 0.81, None),  # 25
        (0.0, 0.69, 1.51633),
        (0.0, d27, None),  # 27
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
