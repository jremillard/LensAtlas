"""Miniature camera lens, 5 elements, 3.82 mm, f/1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.00095306, 0.051657, -0.37904, 1.8068, -5.4113, 9.9855, -11.117, 6.7999, -1.7784),
    2: (0.0, -0.1412, 0.009344, 0.62098, -2.3629, 5.132, -6.1944, 2.2864, 2.3858, -1.9253),
    3: (0.0, -0.13577, 0.26156, 0.37612, -0.86048, -4.1704, 22.201, -43.915, 41.687, -15.654),
    4: (0.0, -0.012992, 0.4682, -2.0263, 14.766, -67.628, 184.65, -295.8, 257.48, -93.417),
    5: (0.0, -0.26401, -0.37723, 3.7179, -22.64, 82.931, -191.14, 268.14, -209.65, 70.193),
    6: (0.0, -0.23148, 0.027383, -0.43358, 2.0715, -6.1226, 10.703, -10.916, 5.97, -1.3209),
    7: (0.0, -0.0015022, -0.093163, 0.19701, -0.30301, 0.29352, -0.18219, 0.069845, -0.014727, 0.0012894),
    8: (-2.2979, 0.051769, -0.068413, 0.067548, 0.017773, -0.055987, 0.033322, -0.0094674, 0.0013505, -7.7883e-05),
    9: (0.0, -0.12609, 0.019689, 0.084771, -0.065945, 0.024833, -0.0055866, 0.00077063, -6.0677e-05, 2.1062e-06),
    10: (-1.0, -0.22494, 0.14434, -0.072926, 0.027294, -0.0073488, 0.0013552, -0.00016243, 1.1542e-05, -3.7221e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3143, 0.6173, 1.55),  # 1
    (5.0203, 0.0681, None),
    (-86.8, 0.22, 1.67),
    (5.8807, 0.3604, None),
    (91.1, 0.3037, 1.55),  # 5
    (25.8597, 0.4123, None),
    (-38.5067, 0.6456, 1.55),
    (-1.6689, 0.5246, None),
    (-2.4219, 0.3068, 1.54),
    (2.6002, 0.3084, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.3828, None),  # 12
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
