"""Miniature camera lens, 6 elements, 1.76 mm, f/1.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.088  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-23.3, 0.124, -0.0742, 0.032, -0.00817, -0.000113, 0.000434),
    2: (-75.7, 0.198, -0.156, -0.0145, 0.12, -0.099, 0.032),
    3: (2.59, 0.0508, -1.05, 0.696, -1.04, 0.661, -0.512),
    4: (7.13, -0.147, -0.884, 1.2, -7.91, -3.42, -0.851),
    6: (25.8, -0.0246, -0.158, -0.628, 1.38, -0.114, 1.7e-08),
    7: (-24.6, -0.773, -0.204, 0.866, -0.563, -1.7, 1.74),
    8: (56.7, -0.406, -1.72, 4.23, -2.13, -0.661, 0.426),
    9: (0.0, -0.322, -0.153, 0.905, -1.33, 1.11, -0.39),
    10: (-99.0, -0.0435, 0.042, -0.131, 0.0853, -0.0467, 0.0359),
    11: (-0.785, 0.452, -0.485, 0.456, -0.0642, -0.0443, 0.00562),
    12: (-4790.0, -0.212, 0.056, 0.00842, -0.00136, -0.000598, 2.1e-05),
    13: (-5.55, -0.135, 0.0671, -0.0319, 0.00914, -0.00131, 6.55e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.405, 0.453, 1.545),  # 1
    (-2.952, 0.239, None),
    (1.364, 0.27, 1.545),
    (1.545, 0.113, None),
    (0.0, 0.095, None),  # 5
    (4.251, 0.526, 1.545),
    (-1.657, 0.062, None),
    (-5.72, 0.2, 1.651),
    (3.25, 0.139, None),
    (86.053, 0.651, 1.545),  # 10
    (-0.714, 0.283, None),
    (4.588, 0.3, 1.535),
    (0.713, 0.257, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.35, None),  # 15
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
