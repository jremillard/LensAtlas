"""Miniature camera lens, 9 elements, 5.8 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.2656, 0.000168, -0.0003047, 0.0006071, -0.0005513, 0.0002113, -1.317e-05, -1.272e-05),
    2: (0.0, -0.01726, 0.02253, -0.01426, 0.004923, -0.0007589, -4.252e-05, 1.983e-05),
    3: (-17.21, -0.02211, 0.0238, -0.01354, 0.004884, -0.0009605, 0.0001707, -1.256e-05),
    4: (-12.17, 0.02063, -0.01413, 0.01174, -0.005642, 0.001975, -0.0004017, 0.0001738),
    5: (0.0, -0.00609, -0.002246, 0.0002805, 0.0002612, 9.861e-05, 9.423e-05, -5.508e-06),
    6: (0.0, -0.003324, -0.0002065, 0.0005026, 0.0002871, 0.0001364, 2.911e-05, -2.275e-05),
    7: (0.0, -0.02177, -0.01027, 5.058e-05, -0.0004391, 0.0002809, 0.0001129, -1.239e-05),
    8: (0.0, -0.008089, -0.01229, -0.00151, 0.0002227, 0.0001992, 8.598e-05, -7.04e-05),
    9: (0.0, -0.01623, -0.002694, 0.001545, 7.326e-05, 4.479e-05, 1.752e-06, -2.479e-05),
    10: (0.0, -0.04539, 0.0001045, 0.001448, 0.000462, 4.553e-05, -4.153e-05, 3.148e-05),
    11: (0.0, -0.04219, -0.0002686, -0.002474, 1.914e-05, 0.0003196, 4.093e-05, -1.716e-05),
    12: (0.0, -0.05265, 0.0104, -0.002135, -0.001281, 0.001131, -0.0002676, 2.132e-05),
    13: (0.6147, -0.0103, 0.02153, -0.01218, 0.004166, -0.0006784, 2.958e-05, 2.364e-06),
    14: (-3.296, -0.01799, 0.01544, -0.008541, 0.002352, -0.0003048, 1.708e-06, -4.103e-07),
    15: (0.0, -0.0216, 7.676e-05, -0.001244, 0.0003266, -5.471e-05, 6.539e-06, -2.502e-07),
    16: (0.0, -0.006717, -0.0009389, -0.0005273, 0.0001135, -8.025e-06, -2.979e-08, 2.344e-08),
    17: (0.0, -0.06915, 0.01525, -0.001782, 0.0001447, -8.462e-06, 3.138e-07, -6.398e-09),
    18: (-4.435, -0.04473, 0.01153, -0.002092, 0.000237, -1.595e-05, 5.79e-07, -8.704e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.505, 0.72, 1.5443),  # 1
    (22.216, 0.054, None),
    (5.135, 0.312, 1.6707),
    (3.236, 0.25, None),
    (5.725, 0.25, 1.6707),  # 5
    (5.186, 0.364, None),
    (146.071, 0.331, 1.5443),
    (39.719, 0.04, None),
    (44.257, 0.319, 1.5443),
    (24.364, 0.25, None),  # 10
    (12.345, 0.497, 1.5443),
    (-10.726, 0.403, None),
    (-2.836, 0.266, 1.6707),
    (-3.069, 0.071, None),
    (4.001, 0.543, 1.5443),  # 15
    (7.632, 0.591, None),
    (-249.837, 0.931, 1.5443),
    (2.797, 0.25, None),
    (0.0, 0.21, 1.5163),
    (0.0, 0.509, None),  # 20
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
