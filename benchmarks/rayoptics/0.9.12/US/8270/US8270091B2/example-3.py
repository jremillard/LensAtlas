"""Projection lens with variable focal length, 7 elements, 1 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

POSITIONS = {  # d2, d7, d17
    1: (1.089, 0.107, 0.000827373),
    2: (0.612, 0.395, 0.001405263),
    3: (1.07, 0.107, 0.0007969303),
    4: (0.593, 0.395, 0.001361505),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 0.28006, -0.50833, 0.62232, -0.54927, -0.19961, 1.191, -1.1188, 0.34251),
    2: (0.0, 0.30086, -0.56231, 0.41603, -0.22972, -0.33204, 0.28901, 0.48068, -0.55007),
}  # fmt: skip


def rows(d2, d7, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-6.981, 0.087, 1.497),  # 1
        (1.018, d2, None),
        (2.452, 0.294, 1.804),
        (-7.695, 1.168, None),
        (0.0, 0.693, None),  # 5
        (4.591, 0.126, 1.7292),
        (-2.206, d7, None),
        (-1.011, 0.054, 1.8467),
        (3.836, 0.107, None),
        (-1.445, 0.307, 1.7292),  # 10
        (-1.226, 0.197, None),
        (28.093, 0.31, 1.755),
        (-1.575, 0.011, None),
        (2.076, 0.247, 1.603),
        (94.059, 0.68, None),  # 15
        (0.0, 1.206, 1.5163),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
