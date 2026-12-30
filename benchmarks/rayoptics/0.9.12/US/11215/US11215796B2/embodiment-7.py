"""Miniature camera lens, 5 elements, 3.73 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0995, 0.011517, -0.0717, 0.536, -2.1149, 5.0415, -7.353, 6.4115, -3.0634, 0.61481),
    2: (39.9228, -0.054133, -0.061344, 0.50119, -1.6703, 2.8425, -2.1491, -0.34692, 1.5555, -0.69625),
    3: (26.1725, -0.12584, 0.11069, -0.11515, 0.33286, -0.77488, 0.83624, -0.35911, 0.0, 0.0),
    4: (6.5111, -0.094627, 0.16086, -0.27742, 0.80538, -1.4153, 1.2834, -0.44002, 0.0, 0.0),
    5: (-99.0, -0.08038, -0.041891, 0.26874, -0.98263, 2.0921, -2.7678, 2.23, -1.0117, 0.20946),
    6: (26.3236, -0.077881, -0.063987, 0.22707, -0.57262, 0.9279, -0.9696, 0.62939, -0.23103, 0.036912),
    7: (-7.1667, -0.0046252, -0.092852, 0.090449, -0.065607, 0.0040098, 0.029192, -0.022509, 0.0072355, -0.00086663),
    8: (0.0041, 0.051992, -0.081906, 0.057156, -0.026509, 0.0032497, 0.0034838, -0.0017414, 0.00031173, -2.0035e-05),
    9: (-99.0, -0.57241, 0.45945, -0.24903, 0.10192, -0.02903, 0.0054033, -0.00062294, 4.0367e-05, -1.1255e-06),
    10: (-6.9338, -0.22486, 0.17027, -0.08529, 0.029213, -0.006754, 0.0010159, -9.4529e-05, 4.9498e-06, -1.1229e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.4443, 0.5653, 1.5),  # 1
    (6.4718, 0.1852, None),
    (5.1691, 0.21, 1.82),
    (3.0193, 0.3867, None),
    (150.0, 0.5931, 1.54),  # 5
    (-8.0397, 0.4811, None),
    (8.1429, 0.6271, 1.54),
    (-3.5814, 0.4381, None),
    (2.9821, 0.24, 1.54),
    (0.8923, 0.3688, None),  # 10
    (0.0, 0.1122, 1.52),
    (0.0, 0.2423, None),  # 12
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
