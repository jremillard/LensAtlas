"""Miniature camera lens, 4 elements, 1.41 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.071  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0353, -0.032582, 0.10816, -0.75077, 2.6654, -5.5304, 6.8243, -4.9343, 1.9259, -0.31373),
    2: (-4.7534, -0.96189, 4.7622, -10.891, 10.956, 2.8832, -19.552, 20.819, -9.8613, 1.8199),
    3: (9.8747, -1.0059, 4.5909, -6.374, -11.957, 62.289, -107.87, 96.582, -44.643, 8.4199),
    4: (77.617, -0.19965, 0.75607, 0.22045, -2.5408, -14.16, 82.426, -161.81, 145.41, -50.698),
    6: (-99.0, 0.44227, -1.7329, 6.3675, -17.878, 35.112, -46.191, 38.222, -17.842, 3.5628),
    7: (-74.1062, 0.023026, 0.19453, -1.1948, 3.9991, -8.8383, 12.226, -10.353, 4.9019, -0.98318),
    8: (-22.2669, -1.0576, 1.5523, -4.7092, 16.768, -42.464, 66.024, -60.253, 29.374, -5.8519),
    9: (-5.1593, -0.6206, 0.78222, -0.60212, -0.035612, 0.62123, -0.68477, 0.38057, -0.1137, 0.014718),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3578, 1.027, 1.546),  # 1
    (-2.3877, 0.0346, None),
    (-3.8565, 0.2385, 1.678),
    (7.8637, 0.0883, None),
    (0.0, 1.0655, None),  # 5
    (2.9661, 0.5571, 1.678),
    (6.6492, 1.4974, None),
    (2.3641, 0.2814, 1.536),
    (0.8296, 0.6152, None),
    (0.0, 0.21, 1.517),  # 10
    (0.0, 1.528411, None),  # 11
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
