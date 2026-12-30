"""Miniature camera lens, 5 elements, 3.88 mm, f/2.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.090618, -0.005477, 0.062562, -0.10468, -0.0044982, 0.21804, -0.22589, 0.0),
    3: (-18.994, -0.10611, 0.094004, -0.03682, -0.035998, 0.014877, -0.053215, 0.0),
    4: (-54.931, -0.19305, 0.20225, 0.11215, -0.17022, -0.10814, 0.15134, 0.0),
    5: (-5.8532, -0.15639, 0.39267, -0.12422, 0.059702, 0.0025292, 0.039534, 0.0),
    6: (20.0, -0.14372, -0.1814, 0.74513, -1.8383, 2.8644, -1.9346, 0.37936),
    7: (2.0929, -0.047035, -0.046313, 0.06814, 0.090268, -0.0062663, -0.028534, 0.0),
    8: (-3.6177, -0.14908, 0.045271, 0.17914, -0.093441, -0.017135, 0.002876, 0.0037245),
    9: (-0.76011, 0.10879, -0.0349, 0.034395, 0.017041, -0.0051615, -0.0058079, 0.00085009),
    10: (-14.084, -0.22137, 0.15633, -0.12221, 0.076115, -0.026469, 0.0046455, -0.00032607),
    11: (-7.5737, -0.10162, 0.048426, -0.022633, 0.0078348, -0.001748, 0.00022427, -1.2325e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.257, None),  # 1
    (1.325, 0.44, 1.53),
    (4.035, 0.15, None),
    (3.547, 0.22, 1.65),
    (2.088, 0.351, None),  # 5
    (-14.711, 0.341, 1.53),
    (-2.38, 0.336, None),
    (-0.775, 0.32, 1.634),
    (-1.014, 0.137, None),
    (1.798, 0.75, 1.53),  # 10
    (1.451, 0.6, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.727, None),  # 13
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
