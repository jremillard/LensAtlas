"""Miniature camera lens, 5 elements, 4.252 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-4.0731906, 0.30454133, -0.15990384, 0.17247286, -0.053178441, -0.02276605, 0.048223278),
    3: (-10.1399077, 0.040884605, 0.071663951, -0.1653985, 0.28153214, -0.35115313, 0.19300135),
    4: (-8.7325444, 0.10926734, 0.0419971, 0.20010795, -0.7299783, 0.83838365, -0.28308539),
    5: (6.397262, 0.050503278, 0.20519314, 0.034434102, -0.293792, 0.40531854, 0.83857848),
    6: (-3.7252706, -0.18102233, -0.030449414, 0.28735459, -0.47439132, 0.14101685, 0.0),
    7: (-10.4797096, -0.1015968, -0.038584449, 0.13304889, -0.055892757, 0.01592869, 0.0),
    8: (-0.41972599, 0.0326494, 0.035012275, -0.16276124, 0.20346862, -0.097182313, 0.017144587),
    9: (-2.9393751, 0.058819137, 0.060098782, -0.076772582, 0.038460773, -0.0094639185, 0.00082664368),
    10: (7.2201964, -0.069397631, 0.035778296, -0.010729204, 0.002148433, -0.0002439266, 1.1524539e-05),
    11: (-10.9999986, -0.084004663, 0.034511556, -0.010919218, 0.0021061098, -0.00021868938, 9.5754576e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.334, None),  # 1
    (1.18899, 0.571, 1.5434),
    (99.6579, 0.088, None),
    (-14.6765, 0.2, 1.63551),
    (3.01732, 0.252, None),  # 5
    (-6.31497, 0.597, 1.63551),
    (-6.65299, 0.411, None),
    (-1.81343, 0.3, 1.5434),
    (-1.31209, 0.681, None),
    (-44.87922, 0.2, 1.5434),  # 10
    (2.04691, 0.5, None),
    (0.0, 0.3, 1.5168),
    (0.0, 0.304, None),  # 13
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
