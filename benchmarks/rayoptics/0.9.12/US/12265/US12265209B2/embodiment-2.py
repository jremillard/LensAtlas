"""Microscope built into a smartphone, 2x, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.075  # no value depends on it
DISTANCE = 0.29  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-6.98, 0.191, 0.00284, -0.197, 0.0884, 0.344, -0.204, -0.02),
    4: (-3.63, 0.361, -0.426, 0.0681, 0.311, 0.0413, 0.0159, -0.136),
    5: (-2.22, 0.269, 1.79, -13.0, 33.6, -95.8, 176.0, -114.0),
    6: (-4.25, 1.87, -4.34, -10.2, 16.1, 50.5, -82.7, 298.0),
    11: (-2.2, -0.0179, -0.0226, 0.000846, -0.0128, 0.00144, -0.0013, 0.0),
    12: (7.23, -0.0581, -0.00777, -7.7e-05, 0.00618, -0.00286, -0.000527, 0.0),
    13: (-0.819, -0.00962, 0.0624, 0.00141, -0.0052, -0.00121, 0.000709, 1.26e-05),
    14: (1.73, -9.56e-05, 0.0488, -0.00522, -0.00193, 0.000511, 9.68e-05, -3.72e-05),
    15: (-37.9, 0.00828, -0.00862, 0.00248, -0.000139, -8.9e-05, -9.82e-06, 7.83e-06),
    17: (-4.64, -0.0855, -0.00392, 0.00603, -0.00103, -2.53e-05, 1.56e-05, -1.32e-06),
    18: (-2.61, -0.0811, 0.0194, -0.00289, 0.00017, 5.02e-06, -8.37e-07, -9.9e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.4, 1.52),  # 1
    (0.0, 0.45, None),
    (-0.70423, 0.31, 1.51),
    (-0.80645, 0.04, None),
    (0.52083, 0.365, 1.51),  # 5
    (0.47393, 0.265, None),
    (-25.84, 0.2, 1.85),
    (1.4388, 0.67, 1.74),
    (-1.4388, 0.1, None),
    (0.0, 0.1, None),  # 10
    (3.003, 0.949, 1.54),
    (-4.1152, 0.499, None),
    (-1.4599, 0.581, 1.64),
    (-3.3445, 0.051, None),
    (9.6154, 1.17, 1.54),  # 15
    (-4.1494, 0.149, None),
    (1.6367, 0.616, 1.53),
    (1.1351, 0.535, None),
    (0.0, 0.42, 1.52),
    (0.0, 0.89, None),  # 20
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
