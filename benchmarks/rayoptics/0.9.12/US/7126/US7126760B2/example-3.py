"""Zoom lens, 15 elements, 4.641 to 58.328 mm, f/1.667 to 2.858. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.23  # no value depends on it

POSITIONS = {  # d7, d14, d22, d27, d30
    1: (1.0, 35.0, 12.4, 2.0, 3.36464),
    2: (28.134, 7.866, 8.787, 5.613, 3.365398),
    3: (34.5, 1.5, 11.345, 3.055, 3.365915),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.183153, 2.40673e-05, 6.75939e-08, -8.81965e-10),
    11: (0.183153, -2.40673e-05, -6.75939e-08, 8.81965e-10),
    16: (-0.181885, -1.41053e-05, -1.37944e-08, 0.0),
    17: (-0.181885, 1.41053e-05, 1.37944e-08, 0.0),
    26: (-1.39166, -3.03277e-05, 8.13292e-08, 0.0),
    27: (-1.39166, 3.03277e-05, -8.13292e-08, 0.0),
}  # fmt: skip


def rows(d7, d14, d22, d27, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (350.0, 2.5, 1.84665),  # 1
        (49.958, 7.75, 1.49699),
        (0.0, 0.2, None),
        (71.366, 4.9, 1.806),
        (700.0, 0.2, None),  # 5
        (44.149, 5.3, 1.83499),
        (135.024, d7, None),
        (135.024, 1.0, 1.83499),
        (10.141, 6.0, None),
        (-21.351, 1.35, 1.60602),  # 10
        (21.351, 1.35, None),
        (26.142, 3.6, 1.84665),
        (-26.142, 1.0, 1.83401),
        (0.0, d14, None),
        (0.0, 2.5, None),  # 15
        (24.306, 3.0, 1.5145),
        (-24.306, 0.8, None),
        (0.0, 1.05, 1.80518),
        (60.0, 3.5, None),
        (-23.088, 1.0, 1.6968),  # 20
        (23.088, 1.8, 1.84665),
        (0.0, d22, None),
        (28.185, 3.0, 1.48749),
        (-28.185, 1.0, 1.84665),
        (55.157, 1.0, None),  # 25
        (15.058, 4.5, 1.5145),
        (-15.058, d27, None),
        (0.0, 20.0, 1.58913),
        (0.0, 3.0, 1.51633),
        (0.0, d30, None),  # 30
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
