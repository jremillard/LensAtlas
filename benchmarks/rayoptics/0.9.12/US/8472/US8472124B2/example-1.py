"""Zoom lens, 9 elements, 4.7972 to 23.9603 mm, f/2.8406 to 5.9893. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.24  # no value depends on it

POSITIONS = {  # d3, d8, d14, d16
    1: (0.4, 6.76865, 2.21851, 2.89658),
    2: (5.23243, 3.42643, 7.5641, 1.19735),
    3: (8.73914, 0.7, 13.77992, 1.48626),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.6858e-05, -1.2805e-06, 1.1979e-08, 0.0),
    2: (0.0, 1.3749e-06, 3.2489e-06, -7.1847e-08, 0.0),
    3: (0.0, 7.4235e-05, -2.1677e-06, 3.405e-08, 0.0),
    6: (38.5355, -0.0018042, -1.9061e-05, 8.6783e-06, -3.159e-07),
    7: (0.0, -0.00019444, 0.0001175, -9.3665e-06, 0.0),
    8: (0.0, -0.002579, 2.1105e-06, 1.1436e-05, -4.3871e-07),
    10: (-0.1243, -0.0024649, -3.4466e-05, -8.8522e-06, -1.2402e-06),
    11: (-6.1126, 5.4821e-06, -4.5069e-05, -1.2007e-05, 0.0),
    16: (0.0, 0.0011529, -8.4167e-05, 1.5496e-06, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (18.5174, 0.1, 1.63387),  # 1
        (11.6731, 2.8, 1.53071),
        (-59.763, d3, None),
        (-53.5764, 0.7, 1.883),
        (5.2689, 1.5, None),  # 5
        (-28.7623, 1.0, 1.63387),
        (-4.9078, 0.8, 1.53071),
        (-489.0342, d8, None),
        (0.0, -0.3, None),
        (3.9451, 1.8, 1.58313),  # 10
        (-9.2478, 0.1, None),
        (4.493, 1.0, 1.6968),
        (6.5183, 0.3, 1.8081),
        (2.5334, d14, None),
        (-135.7808, 1.5, 1.53071),  # 15
        (-11.5417, d16, None),
        (0.0, 0.3, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5524, None),  # 20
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
