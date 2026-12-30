"""Camera lens, 6 elements, 16.57 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.83  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-8.93, 0.00222, -0.00016, 7.74e-06, 3.66e-06, -8.91e-07, 9.41e-08, -5.32e-09, 1.57e-10, -1.89e-12),
    3: (4.56, 0.000758, -0.000139, -5.02e-06, 1.14e-05, -2.7e-06, 3.12e-07, -1.98e-08, 6.61e-10, -9.09e-12),
    7: (0.86, -0.000832, 0.000538, -0.000826, 0.00049, -0.000172, 3.68e-05, -4.75e-06, 3.43e-07, -1.07e-08),
    8: (-1.16, 0.00688, -0.00174, 0.000456, -0.000151, 4.6e-05, -9.91e-06, 1.34e-06, -1.02e-07, 3.26e-09),
    9: (3.28, -0.000334, 0.000205, 2.36e-05, -2.42e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.03, -0.00658, 0.00215, 8.56e-05, 8.93e-06, -9.91e-05, 6.2e-05, -1.75e-05, 2.41e-06, -1.3e-07),
    11: (-41.2, -0.00387, -1.01e-05, 0.000198, -5.19e-05, -4.29e-06, 4.17e-07, 1.02e-16, 1.46e-18, 3.14e-20),
    12: (95.4, 0.00456, -0.000104, -0.000167, -1.6e-05, 8.98e-07, 1.73e-07, -1.96e-08, -1.45e-18, -1.9e-20),
    13: (-89.6, 0.00491, 0.00175, -0.00119, 0.000219, -1.52e-05, 4.63e-09, 5.37e-08, -2.62e-09, 4.01e-11),
    14: (-1.78, 0.00587, 0.00113, -0.00168, 0.00065, -0.000157, 2.49e-05, -2.38e-06, 1.23e-07, -2.58e-09),
    15: (0.0, -0.00652, -0.00138, 5.59e-05, 1.49e-05, -1.36e-06, 0.0, 0.0, 0.0, 0.0),
    16: (-1.12, -0.0152, 0.000801, -3.32e-05, 1.82e-06, -8e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (9.031, 1.3, 1.536),
    (13.7, 1.15, None),
    (0.0, 3.2, 1.931),
    (0.0, 3.2, 1.931),  # 5
    (0.0, 3.3, None),
    (4.063, 1.772, 1.536),
    (-12.725, 0.183, None),
    (-11.76, 1.004, 1.619),
    (3.852, 1.301, None),  # 10
    (-363.164, 0.4, 1.546),
    (-25.189, 0.312, None),
    (-21.183, 1.036, 1.667),
    (-4.177, 0.637, None),
    (-20.603, 0.618, 1.644),  # 15
    (7.933, 4.3, None),
    (0.0, 0.21, 1.518),
    (0.0, 1.327, None),  # 18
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
