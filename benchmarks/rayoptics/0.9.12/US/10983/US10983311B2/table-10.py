"""Miniature camera lens, 7 elements, 4.07 mm, f/1.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1407, -0.01328, 0.001715, -0.04567, 0.096219, -0.12051, 0.092374, -0.04098, 0.009691, -0.00098),
    2: (0.8795, 0.045643, -0.23119, 0.2944, -0.21357, 0.17272, -0.1862, 0.15202, -0.06641, 0.011273),
    3: (0.4001, 0.076183, -0.17388, 0.037254, 0.52491, -1.1595, 1.3305, -0.90618, 0.34679, -0.05812),
    4: (77.961, -0.02943, 0.1515, -0.61535, 1.3425, -1.7291, 1.3022, -0.49795, 0.047796, 0.013479),
    5: (-5.7666, -0.10674, 0.22393, -0.56442, 1.0346, -0.91719, 0.028464, 0.67467, -0.53732, 0.13529),
    6: (-0.5726, -0.0835, 0.047523, 0.33653, -1.6152, 4.2243, -6.5766, 6.0761, -3.0648, 0.64999),
    7: (99.0, -0.03431, -0.01621, -0.07566, 0.31303, -0.87483, 1.4736, -1.4359, 0.75133, -0.16026),
    8: (99.0, -0.10851, 0.084564, -0.37171, 1.2241, -2.6011, 3.1365, -2.0845, 0.70702, -0.09325),
    9: (-62.9492, -0.20525, 0.18037, -0.59399, 1.8094, -3.3115, 3.3648, -1.8338, 0.47944, -0.04219),
    10: (60.2009, -0.17221, 0.089478, -0.27587, 0.79895, -1.2595, 1.1176, -0.56265, 0.15038, -0.01659),
    11: (-99.0, -0.02923, -0.04974, -0.09811, 0.27786, -0.29163, 0.16261, -0.05, 0.007997, -0.00052),
    12: (-6.3068, -0.04425, -0.01551, -0.02352, 0.051581, -0.02758, 0.006541, -0.00067, 7.5e-06, 2.28e-06),
    13: (-1.2288, -0.14208, -0.00231, 0.062596, -0.03301, 0.008502, -0.00127, 0.000111, -5.2e-06, 9.86e-08),
    14: (-9.8764, -0.14553, 0.097589, -0.05195, 0.020517, -0.00588, 0.001166, -0.00015, 1.12e-05, -3.7e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9221, 0.4281, 1.55),  # 1
    (2.9051, 0.03, None),
    (2.4925, 0.6196, 1.55),
    (20.1206, 0.0037, None),
    (3.1415, 0.22, 1.67),  # 5
    (1.9115, 0.3306, None),
    (61.0157, 0.4196, 1.55),
    (-282.264, 0.1085, None),
    (12.2304, 0.3, 1.67),
    (11.7356, 0.2831, None),  # 10
    (-73.1517, 0.6596, 1.55),
    (-1.3269, 0.2632, None),
    (-3.7847, 0.3, 1.54),
    (1.5159, 0.313, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.5, None),  # 16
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
