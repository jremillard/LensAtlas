"""Miniature camera lens, 7 elements, 4.27 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.1953, 0.0165, 0.00769, -0.0729, 0.154, -0.2, 0.161, -0.0776, 0.0209, -0.00245),
    2: (-10.5826, 0.012, -0.0984, 0.107, -0.0981, 0.111, -0.0822, 0.0303, -0.00274, -0.000773),
    3: (-7.6667, 0.0565, -0.0826, -0.0275, 0.272, -0.495, 0.556, -0.383, 0.145, -0.0231),
    4: (-13.1351, -0.0192, -0.162, 0.237, -0.1, -0.0332, -0.0166, 0.0836, -0.0524, 0.00998),
    5: (0.0, -0.0598, -0.121, 0.503, -0.97, 1.48, -1.71, 1.27, -0.512, 0.0854),
    6: (-1.7474, -0.0281, -0.06, 0.598, -1.7, 2.96, -3.31, 2.26, -0.837, 0.128),
    7: (0.0, -0.0586, 0.0278, -0.562, 2.16, -4.65, 6.12, -4.89, 2.19, -0.419),
    8: (50.0, 0.00778, -0.0702, -0.0536, 0.0525, 0.0201, -0.0347, 0.00521, 0.0123, -0.00492),
    9: (0.0, -0.0516, 0.308, -0.866, 1.36, -1.53, 1.15, -0.519, 0.127, -0.0129),
    10: (-99.0, -0.26, 0.51, -0.779, 0.828, -0.647, 0.355, -0.124, 0.0242, -0.00199),
    11: (-11.0017, -0.145, 0.193, -0.25, 0.229, -0.159, 0.0723, -0.0196, 0.00295, -0.000192),
    12: (0.0, -0.0353, 0.0334, -0.0339, 0.0303, -0.0271, 0.0142, -0.00388, 0.000523, -2.78e-05),
    13: (-0.7995, 0.0291, 0.00984, -0.0236, 0.0216, -0.0089, 0.00199, -0.000255, 1.76e-05, -5.14e-07),
    14: (0.0, 0.00232, -0.0153, 0.00635, -0.000795, -0.000286, 0.000124, -1.96e-05, 1.48e-06, -4.51e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9978, 0.4734, 1.54),  # 1
    (2.9877, 0.1078, None),
    (2.3721, 0.5876, 1.55),
    (13.196, 0.0336, None),
    (6.9709, 0.21, 1.67),  # 5
    (3.1138, 0.387, None),
    (24.6894, 0.4016, 1.55),
    (-15.7861, 0.1947, None),
    (-7.5275, 0.3309, 1.67),
    (40.7259, 0.2466, None),  # 10
    (2.2163, 0.559, 1.55),
    (-5.6584, 0.3969, None),
    (-1.4343, 0.3, 1.54),
    (26.9094, 0.569, None),
    (0.0, 0.2471, 1.52),  # 15
    (0.0, 0.105, None),  # 16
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
