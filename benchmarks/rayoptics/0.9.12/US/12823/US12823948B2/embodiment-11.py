"""Camera lens, 6 elements, 16.57 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.83  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-9.05, 0.00239, -0.000308, 6.31e-05, -8.25e-06, 6.6e-07, -3e-08, 6.45e-10, -1.37e-12, -1.16e-13),
    3: (4.8, 0.00103, -0.000341, 8.24e-05, -1.09e-05, 7.78e-07, -2.2e-08, -4.77e-10, 4.32e-11, -6.86e-13),
    7: (0.819, -0.000918, 0.000548, -0.00077, 0.000437, -0.000147, 3.02e-05, -3.75e-06, 2.58e-07, -7.64e-09),
    8: (-0.851, 0.00659, -0.00157, 0.00035, -0.000101, 3.05e-05, -6.65e-06, 9e-07, -6.78e-08, 2.13e-09),
    9: (3.05, -0.000307, 0.000203, 2.36e-05, -2.29e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-0.981, -0.00516, 0.00109, 0.000478, 7.95e-05, -0.000253, 0.000131, -3.24e-05, 3.99e-06, -1.96e-07),
    11: (-95.5, -0.00361, -3.15e-05, 0.000195, -5.14e-05, -3.97e-06, 4.98e-07, 3.67e-10, 1.92e-10, -2.47e-17),
    12: (87.4, 0.00428, -9.12e-05, -0.000161, -1.53e-05, 1.04e-06, 1.89e-07, -1.86e-08, 5.58e-11, -4.45e-11),
    13: (-73.8, 0.00598, 0.00112, -0.00124, 0.000298, -3.38e-05, 2.1e-06, -7.26e-08, 1.3e-09, -9.42e-12),
    14: (-1.86, 0.00659, 0.00169, -0.00273, 0.00116, -0.000282, 4.23e-05, -3.79e-06, 1.83e-07, -3.66e-09),
    15: (-9.72e-13, -0.00461, -0.00382, 0.0055, -0.00918, 0.00905, -0.00562, 0.00233, -0.000662, 0.00013),
    16: (-1.49, -0.0137, -0.00119, 0.000499, 0.00121, -0.00192, 0.00146, -0.000696, 0.000225, -5.04e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (9.196, 1.3, 1.536),
    (14.126, 1.15, None),
    (0.0, 3.2, 1.931),
    (0.0, 3.2, 1.931),  # 5
    (0.0, 3.3, None),
    (4.101, 1.926, 1.536),
    (-11.592, 0.148, None),
    (-11.579, 0.943, 1.619),
    (4.015, 1.526, None),  # 10
    (-60.135, 0.4, 1.546),
    (-26.286, 0.218, None),
    (-18.743, 1.062, 1.667),
    (-4.196, 0.67, None),
    (-42.827, 0.653, 1.644),  # 15
    (6.806, 4.3, None),
    (0.0, 0.21, 1.518),
    (0.0, 1.045, None),  # 18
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
