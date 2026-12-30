"""Miniature camera lens, 5 elements, 3.398 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.16083, -0.026704, 0.029338, -0.20099, 0.248, -0.20019, 0.0),
    2: (-45.383, 0.011913, -0.013865, -0.055818, -0.2763, 0.46606, 0.0),
    4: (43.205, -0.032452, 0.27084, -0.60181, 0.7088, -0.1758, 0.0),
    5: (-7.6099, 0.15519, 0.1779, -0.44645, 0.64755, 0.0057602, 0.0),
    6: (-765.38, 0.020095, -0.076563, 0.037286, 0.15787, -0.45503, 0.0),
    8: (-167.63, -0.058395, 0.016349, -0.2739, 0.26753, -0.10632, -0.070132),
    9: (12.243, 0.027568, -0.065948, 0.030434, -0.0052851, -0.0058282, 0.0026442),
    10: (-16.82, -0.24472, 0.073622, 0.012465, -0.0073749, 0.00039514, 9.9209e-05),
    11: (-7.4201, -0.14069, 0.052461, -0.018909, 0.0035234, -0.00031095, 2.58e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.317, 0.6339, 1.53156),  # 1
    (-6.0634, 0.0, None),
    (0.0, 0.04, None),
    (6.6704, 0.3, 1.634),
    (1.6144, 0.232, None),  # 5
    (9.3977, 0.355, 1.53156),
    (0.0, 0.3262, None),
    (-3.3775, 0.4787, 1.634),
    (-5.0958, 0.055, None),
    (1.4755, 0.5261, 1.53156),  # 10
    (1.1182, 0.1657, None),
    (0.0, 0.3, 1.62),
    (0.0, 0.44, None),  # 13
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
