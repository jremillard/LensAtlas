"""Zoom lens, 14 elements, 1 to 6.72 mm, f/2.45 to 3.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d22, d27
    1: (0.2, 2.85, 0.44, 1.136077),
    2: (1.95, 1.48, 1.74, 1.197312),
    3: (4.5, 0.51, 3.67, 0.8688293),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (7.8493, 0.00656602, 0.00269281, -0.035425, 0.0133648),
    11: (-1.19232, -0.00792173, 0.00807633, -0.0431266, 0.0239379),
    15: (-0.468634, -0.00778692, 0.000748254, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d22, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (8.284, 0.24, 1.84666),  # 1
        (5.299, 0.72, 1.603112),
        (57.734, 0.03, None),
        (6.373, 0.43, 1.603112),
        (22.15, d5, None),  # 5
        (8.435, 0.15, 1.772499),
        (1.29, 0.65, None),
        (-6.665, 0.12, 1.712995),
        (2.549, 0.2, None),
        (4.066, 0.43, 1.84666),  # 10
        (-3.351, 0.06, None),
        (-2.205, 0.12, 1.88299),
        (-6.318, d13, None),
        (0.0, 0.11, None),
        (1.472, 0.54, 1.7433),  # 15
        (42.174, 0.54, 1.698947),
        (1.38, 0.15, None),
        (4.552, 0.11, 1.60342),
        (1.606, 0.62, 1.455999),
        (-3.059, 0.27, None),  # 20
        (2.754, 0.35, 1.43387),
        (26.997, d22, None),
        (2.789, 0.38, 1.696797),
        (-14.208, 0.12, 1.72825),
        (17.535, 0.27, None),  # 25
        (0.0, 0.32, 1.51633),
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
