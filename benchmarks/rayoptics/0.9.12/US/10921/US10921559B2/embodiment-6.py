"""Miniature camera lens, 5 elements, 4.15 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-1.2814, 0.0073799, 0.0024893, -0.0016861, 0.00028, 0.0001091, -3.6239e-05, -9.0662e-06, 0.0, 0.0),
    3: (0.0, 0.00094031, -0.0066069, 0.0049252, -0.0026603, 0.0002539, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 0.00095265, -0.095815, 0.13691, -0.12618, 0.062684, -0.015418, 0.0012432, 0.0, 0.0),
    5: (99.5331, -0.0045325, -0.0083016, -0.023432, 0.023604, -0.013308, 0.0038596, -0.00045369, 0.0, 0.0),
    6: (0.0, -0.023265, 0.044086, -0.059364, 0.036741, -0.012658, 0.0015945, 0.0, 0.0, 0.0),
    7: (0.0, -0.19837, 0.283, -0.35992, 0.29724, -0.16084, 0.05708, -0.013074, 0.0017694, -0.00010568),
    8: (0.0, -0.14764, 0.15332, -0.16266, 0.1006, -0.036619, 0.0070344, -0.00054492, 0.0, 0.0),
    9: (-0.0652, 0.029384, -0.0053307, 7.0251e-05, 0.00016645, 2.4458e-05, -6.7553e-06, 0.0, 0.0, 0.0),
    10: (-1.1353, 0.021522, 0.00066265, -6.3204e-05, -1.1279e-05, 8.1851e-07, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.0015191, 0.001174, -0.00067346, 8.7332e-05, -5.0294e-06, 1.2242e-07, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.45, None),  # 1
    (2.6923, 0.7182, 1.85),
    (5.1725, 0.6143, None),
    (-126.081, 0.6588, 1.53),
    (-51.0563, 0.2615, None),  # 5
    (17.5198, 0.425, 1.53),
    (3.9829, 0.1587, None),
    (2.7851, 0.6981, 1.53),
    (-2.6451, 0.715, None),
    (-1.6751, 0.4704, 1.53),  # 10
    (-82.0468, 0.05, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.52, None),  # 13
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
