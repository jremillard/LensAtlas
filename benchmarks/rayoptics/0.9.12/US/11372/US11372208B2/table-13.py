"""Miniature camera lens, 5 elements, 5.48 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-9.5666, 0.40041, -0.70749, 1.6547, -3.3189, 5.0945, -5.4596, 3.7986, -1.5318, 0.27199),
    2: (54.5977, -0.0064119, 0.065443, -0.31897, 1.1579, -2.7161, 4.0619, -3.7367, 1.9299, -0.42823),
    3: (-0.4469, 0.014802, 0.071979, 0.098156, -0.84583, 2.2316, -3.2583, 2.7343, -1.2101, 0.20754),
    4: (-75.4275, 0.06456, 0.14448, -0.45426, 1.7448, -4.3049, 6.9228, -6.7009, 3.5536, -0.76807),
    5: (99.0, -0.12953, 0.11317, -0.23798, 1.0348, -2.482, 4.0052, -4.0925, 2.3475, -0.57843),
    6: (-99.0, -0.084495, 0.13325, -0.29341, 0.85003, -1.3964, 1.5454, -1.1279, 0.49236, -0.10127),
    7: (-4.3761, -0.11744, -0.0042185, -0.00551, 0.014401, -0.0073035, 0.0004108, 0.0010007, -0.00035066, 3.5649e-05),
    8: (-3.3809, -0.071518, -0.0031682, 0.0043115, 0.0048771, -0.0059242, 0.0026387, -0.00061343, 7.5367e-05, -3.92e-06),
    9: (-0.2454, -0.070617, 0.048901, -0.023719, 0.0084964, -0.0024257, 0.0005118, -6.9877e-05, 5.3706e-06, -1.7602e-07),
    10: (-89.0653, -0.041002, -0.001555, 0.0078805, -0.0045865, 0.0015902, -0.00034679, 4.5494e-05, -3.2388e-06, 9.5452e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.4468, 0.6411, 1.55),  # 1
    (16.9573, 0.2419, None),
    (-5.2708, 0.23, 1.64),
    (5.4463, 0.3684, None),
    (27.5825, 0.2454, 1.67),  # 5
    (-20.9651, 1.1456, None),
    (2.6105, 0.3058, 1.55),
    (1.7377, 0.5092, None),
    (9.3133, 0.6346, 1.64),
    (5.5519, 0.098, None),  # 10
    (0.0, 0.3, 1.52),
    (0.0, 0.59, None),  # 12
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
