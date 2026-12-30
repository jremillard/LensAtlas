"""Miniature camera lens, 6 elements, 3.92 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.43, -0.00134, -8.44e-05, 1.01e-06, 4.07e-08, 0.0),
    4: (-0.46, -0.00445, -0.00111, -1.72e-06, -3.87e-06, 0.0),
    5: (-2.71, -0.00014, -0.000417, -9.7e-05, 1.78e-05, 0.0),
    6: (-1.93, -0.00199, 0.00245, -0.000795, 0.000249, 0.0),
    8: (2.75, -0.0112, 0.0012, -0.000981, 3.75e-05, 0.0),
    9: (1.12, -0.0274, 0.0187, -0.00756, 0.00129, 0.0),
    10: (2.83, -0.0186, 0.0218, -0.0106, 0.00181, 3.99e-05),
    11: (41.65, 0.00564, 0.0078, -0.00321, 0.000424, -1.01e-05),
    12: (-75.79, -0.016, -0.000834, 0.000693, -0.00011, 2.92e-07),
    13: (-0.73, -0.0291, 0.00401, -0.000524, 4.19e-05, -1.79e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.463, 0.804, 1.59),  # 1
    (5.018, 2.652, None),
    (7.602, 3.909, 1.65),
    (2.356, 1.117, None),
    (4.813, 2.976, 1.68),  # 5
    (-6.538, 0.238, None),
    (0.0, -0.108, None),
    (3.968, 1.527, 1.54),
    (-3.592, 0.199, None),
    (-4.97, 0.99, 1.66),  # 10
    (12.771, 1.048, None),
    (7.762, 1.148, 1.54),
    (3.913, 0.982, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3, None),  # 15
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
