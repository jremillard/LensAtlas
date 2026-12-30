"""Zoom lens, 12 elements, 1 to 31.35 mm, f/1.65 to 3.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d20, d25
    1: (0.28, 10.59, 4.52, 2.157542),
    2: (8.9, 1.97, 2.05, 4.629639),
    3: (10.54, 0.32, 4.28, 2.41036),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (2.53535, 0.00102195, 0.000150257, -7.45575e-06, 2.88428e-06),
    23: (-6.32967, 1.83073e-05, -6.82268e-05, 0.000120294, -7.19961e-05),
}  # fmt: skip


def rows(d5, d13, d20, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (22.935, 0.44, 1.84666),  # 1
        (9.291, 1.5, 1.622992),
        (-273.258, 0.05, None),
        (9.603, 0.82, 1.834807),
        (26.112, d5, None),  # 5
        (4.74, 0.2, 1.804),
        (1.527, 1.0, None),
        (-5.294, 0.17, 1.772499),
        (4.724, 0.05, None),
        (3.071, 0.65, 1.84666),  # 10
        (-19.602, 0.11, None),
        (-6.087, 0.17, 1.834),
        (91.367, d13, None),
        (0.0, 0.35, None),
        (9.408, 0.8, 1.583126),  # 15
        (-6.767, 0.05, None),
        (8.654, 0.62, 1.603112),
        (-9.191, 0.16, None),
        (-4.58, 0.2, 1.834807),
        (67.415, d20, None),  # 20
        (3.92, 0.17, 1.805181),
        (2.284, 0.9, 1.583126),
        (-6.947, 1.15, None),
        (0.0, 0.87, 1.51633),
        (0.0, d25, None),  # 25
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
