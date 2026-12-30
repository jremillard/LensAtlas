"""Miniature camera lens, 6 elements, 5.99 mm, f/2.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.3076, 0.012419, -0.025426, 0.086914, -0.15123, 0.16526, -0.11389, 0.04837, -0.011459, 0.0011124),
    2: (24.508, -0.020629, 0.20158, -0.54275, 1.0022, -1.2803, 1.0825, -0.57447, 0.17243, -0.022198),
    3: (-38.6712, -0.10714, 0.39838, -0.84214, 1.2414, -1.2706, 0.87336, -0.38193, 0.096671, -0.010846),
    4: (-67.9587, 0.010792, 0.14699, -0.54354, 1.3167, -2.2049, 2.4067, -1.6179, 0.60583, -0.097729),
    5: (-16.7985, -0.10582, 0.2529, -1.9124, 8.9829, -28.83, 56.874, -67.38, 43.889, -12.037),
    6: (-68.099, -0.51319, 2.7557, -10.954, 32.149, -66.152, 90.322, -78.03, 38.622, -8.3164),
    7: (-60.9813, -0.41294, 1.7583, -6.1191, 16.771, -31.408, 38.48, -30.036, 13.642, -2.7356),
    8: (-12.9421, -0.25876, 0.58786, -1.2378, 2.5672, -3.751, 3.7196, -2.455, 0.96794, -0.16916),
    9: (0.0, -0.010522, -0.0027876, -0.0040873, -0.018313, 0.072069, -0.073556, 0.034408, -0.0077817, 0.00069258),
    10: (0.0, 0.013108, -0.011331, 0.022721, -0.043029, 0.044684, -0.025148, 0.0077913, -0.0012692, 8.7127e-05),
    11: (1.3041, -0.081952, 0.04755, 0.0076394, -0.022892, 0.012214, -0.0032717, 0.00048221, -3.6277e-05, 1.0239e-06),
    12: (0.0, -0.13006, 0.1026, -0.090104, 0.067683, -0.035811, 0.012129, -0.0025007, 0.00028481, -1.3579e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5566, 1.1419, 1.55),  # 1
    (-10.8061, 0.1126, None),
    (-8.294, 0.24, 1.67),
    (4.1116, 0.5971, None),
    (-5.7656, 0.2872, 1.67),  # 5
    (-2.6559, 0.0661, None),
    (-4.9595, 0.24, 1.55),
    (4.9555, 0.6241, None),
    (-12.0, 0.3373, 1.55),
    (-12.0, 0.6065, None),  # 10
    (-5.2845, 0.47, 1.64),
    (-115.5665, 0.0626, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.5444, None),  # 14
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
