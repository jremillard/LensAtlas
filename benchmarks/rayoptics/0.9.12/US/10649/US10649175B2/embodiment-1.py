"""Miniature camera lens, 7 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.28646, 0.0075536, 0.0025725, 0.00010962, 0.017813, -0.039834, 0.040453, -0.016123),
    2: (-1.5622, -0.013578, 0.0065241, 0.019124, -0.041164, 0.048501, -0.030241, 0.0067255),
    3: (66.441, -0.067514, 0.048807, 0.044343, -0.15379, 0.20444, -0.15018, 0.048182),
    4: (-29.989, 0.025879, -0.066482, 0.20644, -0.43424, 0.57199, -0.45016, 0.14667),
    5: (19.947, -0.098166, -0.098993, 0.13412, -0.070964, -0.050935, 0.065289, -0.025562),
    6: (-90.0, -0.11086, 0.060203, -0.017958, 0.075596, -0.16242, 0.14397, -0.043299),
    7: (15.529, -0.10753, 0.15207, -0.1527, 0.098412, -0.055577, 0.025642, -0.0052587),
    8: (-70.884, -0.10181, 0.036373, -0.012221, -0.0049693, 0.014911, -0.01246, 0.0039343),
    9: (-12.709, -0.080732, 0.023465, -0.030632, 0.025703, -0.010518, 0.0027583, -0.00038298),
    10: (50.756, -0.18671, 0.096986, -0.041056, 0.011593, -0.00038124, -0.00020982, -9.4187e-06),
    11: (-3.7068, -0.077694, -0.076904, 0.054646, -0.0039895, -0.012166, 0.0051539, -0.00060784),
    12: (2.8347, 0.052872, -0.22099, 0.18426, -0.084385, 0.021939, -0.0029799, 0.00016324),
    13: (6.6077, -0.25193, 0.15927, -0.038749, 0.00168, 0.0011944, -0.00024312, 1.4575e-05),
    14: (-11.994, -0.16913, 0.11861, -0.048441, 0.0122, -0.0018702, 0.00015923, -5.7741e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.049, 0.25, 1.725),  # 1
    (6.567, 0.223, None),
    (8.651, 0.236, 1.645),
    (3.548, 0.316, None),
    (-5.627, 0.2, 1.645),  # 5
    (-43.756, 0.038, None),
    (5.672, 0.55, 1.544),
    (-8.312, 0.58, None),
    (8.393, 0.48, 1.535),
    (21.92, 0.24, None),  # 10
    (2.014, 0.396, 1.535),
    (4.563, 0.496, None),
    (-6.143616, 0.27, 1.535),
    (2.204163, 0.1, None),
    (0.0, 0.21, 1.516),  # 15
    (0.0, 0.465, None),  # 16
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
