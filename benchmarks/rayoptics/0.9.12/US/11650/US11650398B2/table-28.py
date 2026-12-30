"""Miniature camera lens, 6 elements, 6.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.33  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.0091489, -0.011224, 0.0087309, 0.0029554, -0.010388, 0.0081103, -0.0029589, 0.00050434, -3.1842e-05),
    2: (0.0, 0.0017356, -0.076954, 0.185, -0.24009, 0.20075, -0.11154, 0.040474, -0.0087078, 0.00082983),
    3: (0.0529, 0.009672, -0.063209, 0.16937, -0.23443, 0.2044, -0.11811, 0.044064, -0.0095065, 0.00086928),
    4: (-3.6714, -0.034085, 0.043294, -0.0023869, -0.063522, 0.06853, -0.025048, -0.0012016, 0.0027514, -0.00046567),
    5: (-99.0, -0.034448, 0.058583, 0.079869, -0.30092, 0.37915, -0.2412, 0.077522, -0.010025, 0.0),
    6: (3.9653, -0.026596, 0.10363, -0.28762, 0.97574, -2.1408, 2.8231, -2.161, 0.88703, -0.15133),
    8: (75.6813, -0.10111, 0.020132, 0.077558, 0.023591, -0.38538, 0.80426, -0.79776, 0.39482, -0.078592),
    9: (98.5449, -0.091072, 0.012314, 0.12543, -0.27581, 0.4185, -0.40853, 0.25256, -0.09089, 0.014296),
    10: (39.0937, -0.013367, -0.082363, 0.11356, -0.12891, 0.097886, -0.048868, 0.014564, -0.0022729, 0.00014103),
    11: (0.0, 0.0037749, -0.079163, 0.09025, -0.072746, 0.039043, -0.013903, 0.0030283, -0.00035571, 1.7092e-05),
    12: (23.4184, -0.23246, 0.097646, -0.016782, -0.0020873, 0.0010292, -6.9418e-05, -1.0303e-05, 1.5708e-06, -5.7442e-08),
    13: (-14.4051, -0.14178, 0.069777, -0.021652, 0.0041266, -0.00048411, 3.1075e-05, -7.922e-07, -9.5859e-09, 6.1369e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.7881, 0.3428, 1.55),  # 1
    (3.8778, 0.12, None),
    (2.5073, 0.8432, 1.55),
    (-62.4713, 0.1255, None),
    (-169.0, 0.342, 1.67),  # 5
    (4.6118, 0.2397, None),
    (0.0, 0.3723, None),
    (13.5935, 0.242, 1.55),
    (12.1952, 1.0364, None),
    (-10.3543, 0.5205, 1.67),  # 10
    (-4.879, 0.4684, None),
    (10.9479, 0.3, 1.55),
    (2.3093, 1.0335, None),
    (0.0, 0.3, 1.52),
    (0.0, 0.3137, None),  # 15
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
