"""Zoom lens, 13 elements, 6.15 to 71.28 mm, f/2.88 to 3.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 435.8  # nm
STOP = 14
EPD = 0.31  # no value depends on it

POSITIONS = {  # d7, d13, d14, d20, d21, d24, d29
    1: (0.8, 25.61, 9.13, 1.1, 3.0, 9.09, 0.784443),
    2: (18.23, 13.43, 1.2, 2.19, 4.99, 12.28, 0.65498),
    3: (31.76, 1.29, 2.48, 4.98, 5.92, 6.87, -0.802326),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.41923, -6.0718e-05, 7.5575e-08, -2.3825e-08, 4.7278e-10),
}  # fmt: skip


def rows(d7, d13, d14, d20, d21, d24, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (71.85, 2.0, 1.85),  # 1
        (31.416, 0.99, 1.6356),
        (40.451, 0.05, 1.5648),
        (37.918, 4.41, 1.4932),
        (-323.443, 0.15, None),  # 5
        (33.43, 3.1, 1.7498),
        (151.878, d7, None),
        (57.767, 0.9, 1.8582),
        (8.856, 3.82, None),
        (-30.42, 0.75, 1.6017),  # 10
        (24.07, 0.79, None),
        (16.552, 1.89, 1.9152),
        (50.082, d13, None),
        (0.0, d14, None),
        (7.672, 2.81, 1.5604),  # 15
        (262.567, 2.3, None),
        (20.63, 0.7, 1.8167),
        (7.094, 0.98, None),
        (36.555, 1.7, 1.6129),
        (-67.789, d20, None),  # 20
        (0.0, d21, None),
        (16.043, 2.65, 1.7753),
        (-12.932, 0.8, 1.7103),
        (116.489, d24, None),
        (0.0, 0.31, 1.5443),  # 25
        (0.0, 0.5, 1.494),
        (0.0, 0.8, None),
        (0.0, 0.5, 1.4983),
        (0.0, d29, None),  # 29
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
