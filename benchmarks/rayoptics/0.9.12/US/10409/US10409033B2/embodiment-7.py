"""Miniature camera lens, 5 elements, 8.299 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.41  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.18691, -0.004967892, 0.003691487, -0.002762565, -0.000308727, 0.000343666, 0.000198659, -0.000123543),
    3: (0.0, 0.030434606, -0.006905411, -0.001492041, 0.002626201, -0.001512125, -0.001707722, 0.001145666),
    4: (0.0, -0.021368719, 0.012539298, -0.001093004, -0.005373573, 0.000122147, 0.001409709, 3.47271e-05),
    5: (-215.26, -0.029533849, 0.003159611, -0.005360819, 0.009560143, -0.003765283, -0.001092351, 0.001044718),
    6: (-2204441.0, 0.025395561, 0.038383065, -0.091685618, -0.018342664, 0.69478028, -1.2843946, 0.70074574),
    7: (11.63239, 0.053924862, 0.17926824, -0.55237348, 0.97136337, 0.69237483, -2.8802972, 1.6662102),
    8: (39.50452, -0.050516792, -0.082589317, 0.069785576, -0.010739466, 0.006071789, 0.009375601, -0.003532232),
    9: (-0.54339, -0.074617694, 0.042373677, 0.017540681, -0.008075551, -0.022775955, -0.005255464, 0.010551663),
    10: (-2.88299, -0.10499084, 0.11567057, -0.011457393, -0.042291227, 0.002272883, 0.00559, 0.000245446),
    11: (0.0, 0.048491682, -0.011887514, -0.010005116, 0.004665908, -0.000321, -0.00034, 8.27339e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (1.55658, 1.416629, 1.48518),
    (-8.30303, 0.032574, None),
    (-45.2809, 0.25, 1.66059),
    (8.825224, 0.483442, None),  # 5
    (325.2802, 0.246758, 2.0018),
    (3.422842, 1.07513, None),
    (-7.65635, 0.789702, 1.66059),
    (-1.35298, 0.024355, None),
    (-1.13915, 0.244, 1.87701),  # 10
    (-4.32779, 0.67, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.897809, None),  # 13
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
