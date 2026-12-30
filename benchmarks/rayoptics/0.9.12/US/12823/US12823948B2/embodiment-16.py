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
    2: (-8.05, 0.00257, -0.000377, 9.54e-05, -1.63e-05, 1.9e-06, -1.48e-07, 7.46e-09, -2.19e-10, 2.83e-12),
    3: (4.85, 0.00111, -0.000449, 0.000137, -2.61e-05, 3.41e-06, -3.08e-07, 1.86e-08, -6.69e-10, 1.07e-11),
    7: (0.89, -0.000509, 0.000145, -0.000536, 0.000363, -0.00014, 3.21e-05, -4.44e-06, 3.39e-07, -1.12e-08),
    8: (-1.64, 0.00743, -0.00222, 0.000797, -0.000314, 9.66e-05, -2e-05, 2.61e-06, -1.91e-07, 5.96e-09),
    9: (2.51, -0.000254, 0.000218, 2.54e-05, -2.33e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.08, -0.00749, 0.00152, 0.00117, -0.000806, 0.000285, -5.03e-05, 2.54e-06, 3.96e-07, -4.22e-08),
    11: (-99.0, -0.00429, 1.13e-05, 0.000214, -5.07e-05, -4.39e-06, 2.98e-07, 9.42e-17, 1.35e-18, 2.98e-20),
    12: (99.0, 0.00495, -0.00011, -0.000173, -1.68e-05, 9.34e-07, 2.15e-07, -2.15e-08, -1.2e-18, -1.5e-20),
    13: (-99.0, 0.00504, 0.00123, -0.000909, 0.00015, -5.1e-06, -9.18e-07, 1.04e-07, -4.14e-09, 5.91e-11),
    14: (-1.75, 0.00609, 0.000743, -0.00144, 0.000573, -0.00014, 2.24e-05, -2.17e-06, 1.13e-07, -2.4e-09),
    15: (0.0, -0.00662, -0.00142, 4.67e-05, 1.48e-05, -1.33e-06, 0.0, 0.0, 0.0, 0.0),
    16: (-1.66, -0.0154, 0.000802, -3.48e-05, 1.63e-06, -5.18e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (8.679, 1.3, 1.536),
    (12.841, 1.15, None),
    (0.0, 3.2, 1.931),
    (0.0, 3.2, 1.931),  # 5
    (0.0, 3.3, None),
    (4.041, 1.713, 1.536),
    (-12.621, 0.172, None),
    (-11.342, 1.082, 1.619),
    (3.97, 1.095, None),  # 10
    (-108.544, 0.403, 1.546),
    (-24.967, 0.395, None),
    (-25.851, 1.243, 1.667),
    (-4.256, 0.63, None),
    (-17.286, 0.619, 1.644),  # 15
    (8.206, 4.3, None),
    (0.0, 0.21, 1.518),
    (0.0, 1.24, None),  # 18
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
