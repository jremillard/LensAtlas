"""Miniature camera lens, 6 elements, 4.39 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0702, -0.0090012, 0.030642, -0.12464, 0.29225, -0.43035, 0.39695, -0.22069, 0.066888, -0.0082642),
    2: (-18.1103, -0.013063, 0.14554, -0.41453, 0.759, -0.84517, 0.49467, -0.050723, -0.093984, 0.036739),
    3: (0.0139, -0.083631, 0.19358, -0.65689, 1.6801, -3.0893, 3.8082, -2.9668, 1.3155, -0.25085),
    4: (-0.5382, -0.06691, 0.030908, 0.12492, -0.63933, 1.1746, -0.3473, -1.3353, 1.4476, -0.43624),
    5: (99.0, 0.009636, 0.13204, -0.84481, 4.4078, -13.187, 24.43, -26.842, 15.845, -3.8745),
    6: (-76.4781, -0.011716, -0.0047342, 0.23439, -0.95137, 2.7618, -4.827, 4.9337, -2.6187, 0.50438),
    7: (22.3218, -0.16967, 0.2501, -2.1108, 9.463, -26.549, 46.756, -50.149, 29.938, -7.658),
    8: (69.3248, -0.11666, -0.017844, -0.066137, -0.014784, 0.4396, -1.0913, 1.4063, -0.93082, 0.24807),
    9: (2.5549, 0.057497, -0.38823, 1.7629, -5.2465, 9.4924, -10.877, 7.7852, -3.1624, 0.5522),
    10: (-0.8622, 0.060311, -0.1204, 0.35543, -0.62809, 0.63014, -0.36362, 0.1198, -0.020962, 0.0015097),
    11: (-7.2277, -0.034666, 0.0077693, -0.011679, 0.0090426, -0.0031138, 0.00058474, -6.2982e-05, 3.6797e-06, -9.0779e-08),
    12: (-86.557, 0.0039143, -0.028935, 0.019185, -0.0082837, 0.0023734, -0.00044512, 5.2111e-05, -3.4293e-06, 9.6489e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7066, 0.6732, 1.55),  # 1
    (13.0814, 0.04, None),
    (3.4654, 0.2548, 1.67),
    (2.0437, 0.1279, None),
    (10.493, 0.4087, 1.55),  # 5
    (-12.8262, 0.3194, None),
    (-6.4413, 0.3087, 1.67),
    (-10.0508, 0.3176, None),
    (-2.3663, 0.4454, 1.65),
    (-1.6383, 0.8829, None),  # 10
    (-2.8728, 0.3, 1.54),
    (5.4425, 0.155, None),
    (0.0, 0.26, 1.52),
    (0.0, 0.4364, None),  # 14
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
