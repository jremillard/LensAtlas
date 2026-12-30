"""Zoom lens, 11 elements, 1 to 9.58 mm, f/1.85 to 2.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d18, d23
    1: (0.14, 3.29, 0.89, 0.561672),
    2: (2.57, 0.87, 0.39, 1.064926),
    3: (3.25, 0.19, 1.16, 0.2890514),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    11: (-0.972348, 0.00141335, 0.00911649, -0.0259143, 0.0442239, 0.00693066, -0.0464573, 0.0, 0.020439),
    16: (-0.0820862, 0.0, -0.00988884, 0.0, 0.0151432, 0.0, -0.0176805, 0.0, 0.00729444),
}  # fmt: skip


def rows(d5, d10, d18, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (10.866, 0.24, 1.84666),  # 1
        (4.636, 1.17, 1.603112),
        (-27.295, 0.04, None),
        (3.969, 0.71, 1.772499),
        (11.415, d5, None),  # 5
        (10.82, 0.14, 1.834807),
        (1.124, 0.64, None),
        (-2.163, 0.14, 1.513225),
        (1.58, 0.44, 1.84666),
        (8.871, d10, None),  # 10
        (1.567, 0.48, 1.583126),
        (12.737, 0.24, None),
        (0.0, 0.19, None),
        (2.351, 0.14, 1.84666),
        (1.419, 0.48, None),  # 15
        (3.449, 0.37, 1.48749),
        (-11.512, 0.24, None),
        (0.0, d18, None),
        (2.383, 0.81, 1.696797),
        (-1.835, 0.12, 1.84666),  # 20
        (-6.931, 0.58, None),
        (0.0, 0.54, 1.51633),
        (0.0, d23, None),  # 23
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
