"""Miniature camera lens, 6 elements, 5.99 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0639, -0.0077, -0.00958, 0.028678, -0.09576, 0.17397, -0.19212, 0.12608, -0.04556, 0.007036),
    2: (0.3743, 0.040455, -0.03606, 0.10279, -0.23377, 0.33994, -0.323, 0.19861, -0.07192, 0.011763),
    3: (99.0, 0.040155, -0.00152, 0.097545, -0.25378, 0.31457, -0.22352, 0.09135, -0.02013, 0.002086),
    4: (5.6781, 0.021174, 0.059349, -0.05075, 0.31394, -1.0549, 1.8166, -1.7202, 0.83235, -0.16061),
    5: (99.0, 0.07115, 0.049807, 0.4794, -2.4123, 6.9462, -12.143, 12.838, -7.5256, 1.8915),
    6: (-11.2589, 0.005688, 0.12453, -0.42552, 2.0016, -6.279, 12.319, -14.485, 9.4024, -2.5714),
    7: (-0.8629, -0.19832, -0.26411, 1.0513, -5.122, 14.21, -24.484, 24.832, -13.94, 3.4444),
    8: (9.3647, -0.12047, -0.25243, 0.67951, -1.4647, 3.4407, -6.4162, 6.9511, -3.8626, 0.86453),
    9: (3.1699, 0.044408, -0.23052, 0.59168, -0.23376, -0.48646, -0.1566, 1.3423, -1.137, 0.29682),
    10: (1.6385, 0.054511, -0.07728, 0.27472, -0.50208, 0.48414, -0.27238, 0.090173, -0.01631, 0.001242),
    11: (-28.0626, -0.06951, 0.02574, -0.00178, -0.00135, 0.00087, -0.00032, 6.52e-05, -7e-06, 3e-07),
    12: (13.6441, -0.05961, 0.005316, 0.001421, -0.00037, -0.00053, 0.000358, -0.0001, 1.44e-05, -8.1e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5917, 0.8769, 1.55),  # 1
    (-7.5349, 0.0602, None),
    (42.8338, 0.2347, 1.67),
    (3.2879, 0.4738, None),
    (-8233.64, 0.2211, 1.55),  # 5
    (5.9057, 0.5265, None),
    (-10.5677, 0.3851, 1.65),
    (-3.9706, 0.0859, None),
    (-2.2971, 0.2135, 1.55),
    (-9.5515, 0.9187, None),  # 10
    (-4.531, 0.666, 1.55),
    (-11.1047, 0.2473, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.3904, None),  # 14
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
