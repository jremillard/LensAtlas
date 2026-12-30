"""Zoom lens for video cameras, 13 elements, 1 to 8 mm, f/2.82 to 2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d21, d28
    1: (0.14, 3.05, 1.27, 1.424817),
    2: (2.31, 0.88, 0.52, 2.172388),
    3: (2.92, 0.27, 0.76, 1.920602),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.39049, -0.0227386, -0.00157114, 0.040605, -0.0757345),
    25: (-107.179, -0.0114345, 0.00464051, -0.0116339, 0.0115046),
}  # fmt: skip


def rows(d5, d13, d21, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (8.06, 0.29, 1.84666),  # 1
        (4.392, 1.15, 1.603112),
        (-97.964, 0.03, None),
        (3.844, 0.68, 1.696797),
        (10.851, d5, None),  # 5
        (4.503, 0.14, 1.806098),
        (1.151, 0.73, None),
        (-2.412, 0.13, 1.701536),
        (10.092, 0.07, None),
        (1.846, 0.51, 1.84666),  # 10
        (-5.031, 0.05, None),
        (-2.572, 0.1, 1.772499),
        (2.756, d13, None),
        (0.0, 0.34, None),
        (2.599, 0.34, 1.583126),  # 15
        (22.473, 0.17, None),
        (8.886, 0.12, 1.846668),
        (4.469, 0.08, None),
        (-21.463, 0.29, 1.48749),
        (-3.041, 0.34, None),  # 20
        (0.0, d21, None),
        (3.143, 0.51, 1.48749),
        (-1.816, 0.12, 1.84666),
        (-3.287, 0.08, None),
        (-17.142, 0.25, 1.583126),  # 25
        (-4.266, 0.51, None),
        (0.0, 0.68, 1.51633),
        (0.0, d28, None),  # 28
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
