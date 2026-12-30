"""Miniature camera lens, 6 elements, 3.82 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-3.3343, 0.057398, 0.037527, -0.15996, 0.25988, -0.24032, 0.11312, -0.021899),
    2: (-80.0, -0.11782, 0.34423, -0.58428, 0.56357, -0.32591, 0.10928, -0.018318),
    3: (80.0, -0.16921, 0.6356, -1.144, 1.3546, -1.0119, 0.46845, -0.10376),
    4: (-23.7094, 0.016396, 0.21256, -0.30961, 0.005985, 0.75499, -1.0248, 0.48868),
    5: (-80.0, -0.11151, -0.13488, 0.70287, -2.0639, 3.2877, -2.7606, 0.99463),
    6: (80.0, -0.086368, 0.016281, -0.15233, 0.22379, -0.15686, 0.055324, -0.0044032),
    7: (6.8274, 0.04149, 0.058795, -0.14831, 0.07199, 0.0012901, -0.015, 0.0042654),
    8: (-12.7501, -0.054914, 0.1426, -0.17289, 0.12654, -0.054654, 0.012391, -0.0011399),
    9: (-68.9524, 0.13587, -0.3254, 0.18288, -0.03852, -9.5312e-05, 0.0012107, -0.00013247),
    10: (51.4808, 0.24095, -0.45694, 0.32287, -0.1295, 0.031508, -0.0042899, 0.00024835),
    11: (-0.8744, -0.19726, 0.015906, 0.056164, -0.029409, 0.0066491, -0.00073602, 3.2644e-05),
    12: (-7.0928, -0.18024, 0.11157, -0.042038, 0.0094157, -0.0012629, 9.3904e-05, -2.9232e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7842, 0.817, 1.62),  # 1
    (-204.9033, 0.0471, None),
    (17.0302, 0.2403, 1.67),
    (3.0836, 0.3422, None),
    (-183.0985, 0.6731, 1.55),  # 5
    (-524.3826, 0.3244, None),
    (-10.8785, 0.4204, 1.55),
    (-1.839, 0.03, None),
    (38.4549, 0.35, 1.65),
    (-25.0081, 0.1026, None),  # 10
    (8.8404, 0.3581, 1.54),
    (1.3043, 0.4978, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3371, None),  # 14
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
