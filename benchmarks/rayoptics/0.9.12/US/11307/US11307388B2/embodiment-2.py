"""Miniature camera lens, 6 elements, 3.256 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (7.386, -0.15291, -0.059209, -0.11532, 0.25841, -1.3421, 2.6392, -1.9909),
    2: (-33.116, -0.25358, 0.23017, -0.2925, 0.18468, 0.7135, -1.6726, 0.99315),
    3: (-15.663, -0.075189, 0.11788, -0.0038691, -0.024517, -0.041331, -0.062111, -0.013729),
    4: (-20.919, -0.066577, -0.078853, -0.097135, 0.15125, -0.084819, -0.04072, 0.027974),
    5: (83.962, -0.17711, -0.13297, -0.076662, 0.14383, 0.17092, -0.0061878, -0.11521),
    6: (0.60064, -0.053242, -0.09693, 0.00178, 0.080324, 0.027796, -0.054279, 0.0305),
    7: (-10.427, -0.096733, 0.029127, 0.006302, -0.042052, -0.027296, 0.0728, -0.018975),
    8: (1.3669, -0.10068, 0.069028, 0.025496, 0.0050923, 0.0082047, 0.0037473, -0.0027831),
    9: (-4.9384, 0.01405, -0.01181, 0.012444, -0.0020473, -0.007736, -0.0020136, 0.0012047),
    10: (-4.384, 0.048202, -0.013911, -0.0021106, 0.00019867, 0.00014041, 6.8451e-05, 1.8193e-05),
    11: (-6.1659, -0.070919, 0.010456, 0.00013884, -4.3867e-05, -4.7461e-06, -2.126e-06, 3.2805e-07),
    12: (-4.3126, -0.039162, 0.0070964, -0.00096482, 5.4976e-05, -2.9359e-07, -1.2161e-07, 5.7099e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.521, 0.301, 1.5445),  # 1
    (2.858, 0.028, None),
    (2.031, 0.46, 1.5445),
    (12.912, 0.172, None),
    (9.166, 0.222, 1.6447),  # 5
    (5.575, 0.247, None),
    (-4.302, 0.386, 1.5352),
    (-1.956, 0.175, None),
    (-0.773, 0.317, 1.6713),
    (-1.14, 0.03, None),  # 10
    (1.121, 0.896, 1.5352),
    (1.131, 1.045, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.1, None),  # 14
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
