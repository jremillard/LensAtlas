"""Miniature camera lens, 9 elements, 2.285 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-18.383, 0.035009, -0.010959, 0.0027671, -0.00051256, 6.7845e-05, -6.1542e-06, 3.6167e-07, -1.2395e-08, 1.8882e-10),
    3: (-8.2042, -0.66894, 2.4139, -4.4732, 5.53, -4.5952, 2.5039, -0.8529, 0.16435, -0.013666),
    4: (-1.8603, -0.87839, 2.495, -3.823, 3.5544, -1.5552, -0.26549, 0.6412, -0.27374, 0.03969),
    5: (2.0109, -0.14069, 0.88865, -2.2737, 4.1632, -4.7141, 3.0096, -0.80677, 0.0, 0.0),
    6: (-8.0767, 0.011989, -0.0029297, -0.01813, 0.012558, -0.011872, 0.0, 0.0, 0.0, 0.0),
    7: (3.4009, -0.034222, -0.081502, 0.19369, -0.2341, 0.12571, -0.027275, 0.0, 0.0, 0.0),
    8: (-9.9895, -0.01994, -0.090885, 0.18602, -0.17357, 0.078437, -0.012601, 0.0, 0.0, 0.0),
    9: (4.9512, -0.061832, -0.28299, 0.65649, -0.73025, 0.52238, -0.20652, 0.033227, 0.0, 0.0),
    10: (-8.3013, -0.045243, -0.29549, 0.94861, -1.6064, 1.6202, -0.92684, 0.27882, -0.034561, 0.0),
    11: (3.0775, -0.44403, 1.2736, -1.6464, 1.1175, -0.43505, 0.098626, -0.01057, 0.0, 0.0),
    12: (-9.999, -0.54688, 1.1881, -1.9501, 2.5202, -2.492, 1.6706, -0.69882, 0.16461, -0.016683),
    13: (-3.9887, -0.017793, -0.26327, 0.49632, -0.45368, 0.23359, -0.06923, 0.011112, -0.00075316, 0.0),
    14: (8.9848, 0.083557, -0.093153, -0.1226, 0.34532, -0.33161, 0.16816, -0.047868, 0.0072517, -0.00045707),
    15: (3.5335, -0.085511, -0.069037, 0.13623, -0.12787, 0.075011, -0.028039, 0.0063441, -0.00077693, 3.8974e-05),
    16: (3.0298, 0.10102, -0.16173, 0.13251, -0.065923, 0.01895, -0.0029235, 0.00016018, 1.2093e-05, -1.4218e-06),
    17: (-0.70448, 0.35208, -0.32142, 0.26081, -0.13875, 0.046075, -0.0095561, 0.0012087, -8.5627e-05, 2.6157e-06),
    18: (-1.2521, -0.12815, 0.012134, 0.02484, -0.016224, 0.0049514, -0.00086522, 8.8417e-05, -4.9327e-06, 1.1647e-07),
    19: (-4.2139, -0.043919, 0.0078377, 0.0014517, -0.0011681, 0.0002893, -3.8207e-05, 2.858e-06, -1.1425e-07, 1.9006e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -2.458, None),  # 1
    (-4.327, 1.114, 1.5444),
    (1.259, 0.05, None),
    (1.146, 0.512, 1.661),
    (2.255, 0.722, None),  # 5
    (4.074, 0.745, 1.5444),
    (-4.596, 0.1, None),
    (-26.14, 0.504, 1.5444),
    (-3.544, 0.05, None),
    (-4.191, 0.43, 1.5444),  # 10
    (-3.823, 0.05, None),
    (3.184, 0.34, 1.68),
    (2.732, 0.148, None),
    (28.878, 0.614, 1.5444),
    (4.423, 0.309, None),  # 15
    (4.859, 0.783, 1.5444),
    (-1.437, 0.05, None),
    (1.854, 0.501, 1.6032),
    (0.855, 0.852, None),
    (0.0, 0.298, 1.5168),  # 20
    (0.0, 0.302, None),  # 21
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
