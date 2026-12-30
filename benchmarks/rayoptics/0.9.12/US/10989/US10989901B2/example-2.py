"""Miniature camera lens, 6 elements, 6.9262 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.108999286, 1.09e-24, -4.27e-36, 1e-47, -1.35e-59, 1.03e-71, -4.13e-84, 6.79e-97),
    2: (0.998803548, 0.037239208, 5.04e-05, -0.00197, 0.000429, -4.23e-05, 2.03e-06, -3.86e-08),
    3: (0.473432126, 0.024067335, 0.027295735, -0.019630308, 0.00519754, -0.000306514, -0.000158039, 2.52e-05),
    4: (-0.139419309, -0.022840984, 0.090583232, -0.158336648, 0.2541712, -0.267349847, 0.136893052, -0.025106993),
    5: (-6.777058665, -0.225509683, 0.218639087, 0.085773811, -0.452361137, 0.369830363, -0.121185635, 0.014485107),
    6: (0.138963086, -0.44649055, 0.305701589, 0.025122088, -0.098661713, 0.040930784, -0.00708053, 0.000462094),
    7: (0.999999924, -0.118452535, -0.147871334, 0.316026392, -0.327626633, 0.169384846, -0.041821082, 0.003941456),
    8: (4.703740249, -1.05e-19, 2.44e-30, -3.58e-41, 3.27e-52, -1.81e-63, 5.54e-75, -7.14e-87),
    9: (-21.30984089, -0.246764617, 0.178313737, -0.059061686, 0.011361076, -0.00127409, 7.68e-05, -1.93e-06),
    10: (-27.08259006, -0.133021884, 0.05325333, -0.012231444, 0.001589243, -0.000111, 3.9e-06, -5.34e-08),
    11: (97.75024463, -7.3e-17, 5.98e-24, -1.98e-31, 2.98e-39, -2.07e-47, 6.58e-56, -7.79e-65),
    12: (-2.410568354, -1.78e-45, 2.94e-67, -1.33e-89, 3.14e-112, -4e-135, 2.59e-158, -6.67e-182),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.450324672, 0.936653, 1.536),  # 1
    (-11.2040274, 0.027023, None),
    (-16.33022207, 0.22, 1.667),
    (4.200315913, 0.437132, None),
    (2.075211629, 0.22, 1.536),  # 5
    (1.235379194, 0.15, None),
    (4.957874783, 0.22, 1.667),
    (4.007088066, 1.617149, None),
    (-2.426080348, 0.4, 1.536),
    (-19.77431236, 0.025, None),  # 10
    (-21.28181615, 0.642042, 1.667),
    (-4.409332441, 0.025, None),
    (0.0, 0.21, 1.518),
    (0.0, 0.639, None),  # 14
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
