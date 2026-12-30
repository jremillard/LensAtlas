"""Camera lens, 7 elements, 3.91 mm, f/1.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0566, -0.01903, 0.075352, -0.25016, 0.48666, -0.60904, 0.48019, -0.23186, 0.061452, -0.00677),
    2: (-9.5792, -0.05464, 0.012288, 0.026543, -0.07778, 0.09976, -0.08442, 0.045863, -0.01418, 0.001875),
    3: (-11.2918, -0.1189, 0.1295, -0.21427, 0.77503, -1.6828, 2.1105, -1.5152, 0.57618, -0.08748),
    4: (-4.6149, -0.07074, -0.02468, 0.72864, -3.2732, 9.7183, -18.78, 22.425, -14.954, 4.2738),
    5: (75.497, -0.06687, 0.080941, -0.69384, 2.0745, -3.6917, 3.3671, -0.56571, -1.4283, 0.8468),
    6: (48.6557, -0.10324, -0.06914, 0.20517, -1.0637, 2.6216, -3.6931, 3.2825, -1.7308, 0.40448),
    7: (99.0, -0.24602, 0.42832, -1.479, 2.9561, -3.6749, 2.7958, -0.97928, -0.11882, 0.13513),
    8: (51.3574, -0.18124, 0.21875, -0.23501, -0.23922, 0.95595, -1.1901, 0.75466, -0.25232, 0.03737),
    9: (92.9118, -0.16076, 0.25397, -0.49472, 1.188, -2.6258, 3.5744, -2.7909, 1.1589, -0.19827),
    10: (-44.7911, -0.15446, -0.14282, 0.71051, -1.2868, 1.3156, -0.8328, 0.3378, -0.08175, 0.008872),
    11: (35.4018, -0.02335, -0.19653, 0.088314, 0.47121, -1.093, 1.0875, -0.58336, 0.16465, -0.01912),
    12: (-9.047, 0.033003, -0.15378, 0.20922, -0.14299, 0.043131, 0.001588, -0.0046, 0.001126, -9e-05),
    13: (-1.4352, -0.26632, 0.20595, -0.11276, 0.06619, -0.02953, 0.008236, -0.00136, 0.000123, -4.7e-06),
    14: (-14.7187, -0.16128, 0.13708, -0.08835, 0.040417, -0.0129, 0.002751, -0.00037, 2.81e-05, -9.1e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.677, 0.7364, 1.546),  # 1
    (5.6504, 0.1491, None),
    (5.5717, 0.23, 1.6656),
    (3.589, 0.208, None),
    (12.1907, 0.4758, 1.546),  # 5
    (-9.406, 0.06, None),
    (-58.4894, 0.2539, 1.6656),
    (12.4212, 0.1608, None),
    (-12.7628, 0.2891, 1.6656),
    (-16.5685, 0.1617, None),  # 10
    (9.3158, 0.4868, 1.546),
    (-1.7122, 0.3004, None),
    (-2.9542, 0.3262, 1.5371),
    (1.6722, 0.3045, None),
    (0.0, 0.11, 1.52),  # 15
    (0.0, 0.5573, None),  # 16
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
