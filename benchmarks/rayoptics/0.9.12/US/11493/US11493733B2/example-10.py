"""Camera lens, 8 elements, 3.94 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1185, -0.00877, -0.0053, -0.00291, -0.00259, 0.002065, -0.00198, 0.000283, 0.00017, -4.3e-05),
    2: (-2.4237, -0.06019, -0.00452, 0.10781, -0.19085, 0.17822, -0.10166, 0.034567, -0.00627, 0.000442),
    3: (16.8044, -0.06187, -0.06203, 0.44817, -0.9933, 1.5044, -1.6761, 1.2929, -0.5945, 0.12046),
    4: (-7.7589, 0.039154, -0.34774, 0.92213, -1.9643, 3.4769, -4.7198, 4.521, -2.5801, 0.65825),
    5: (-14.5382, 0.070249, -0.27095, 0.32605, -0.27031, -0.20632, 1.2333, -1.7259, 1.1772, -0.3395),
    6: (-2.9412, -0.02449, 0.038308, -0.32285, 1.4964, -4.9643, 10.449, -12.974, 8.806, -2.5179),
    7: (63.9173, -0.10366, 0.12711, -1.1225, 4.8751, -13.559, 23.684, -25.329, 15.235, -3.9248),
    8: (70.7382, -0.17012, 0.052909, -0.51906, 1.5278, -2.5063, 2.5767, -1.6599, 0.63692, -0.11493),
    9: (-99.0, -0.2255, 0.24473, -1.1699, 2.3289, -1.8578, -0.81885, 2.8802, -2.1761, 0.56614),
    10: (11.9305, -0.21791, 0.5124, -1.5638, 2.8925, -3.156, 1.8131, -0.35358, -0.11779, 0.05078),
    11: (-99.0, -0.24916, 0.51136, -0.90429, 0.97534, -0.41707, -0.2611, 0.35607, -0.13051, 0.015088),
    12: (-99.0, -0.1966, 0.22029, -0.28091, 0.18195, 0.08308, -0.2447, 0.17675, -0.05622, 0.006779),
    13: (99.0, -0.0035, -0.07262, -0.01036, 0.097655, -0.0872, 0.01101, 0.019952, -0.01068, 0.001749),
    14: (-12.3815, -0.04162, 0.11921, -0.30604, 0.43746, -0.35695, 0.17208, -0.04867, 0.007485, -0.00048),
    15: (-1.1266, -0.23748, 0.15875, -0.08762, 0.05755, -0.02484, 0.00576, -0.00062, 1.18e-05, 1.9e-06),
    16: (-11.3881, -0.15542, 0.1231, -0.07227, 0.030362, -0.00897, 0.001793, -0.00023, 1.7e-05, -5.5e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8571, 0.6894, 1.55),  # 1
    (12.1686, 0.1176, None),
    (11.0595, 0.23, 1.67),
    (3.9328, 0.0473, None),
    (3.4032, 0.23, 1.67),  # 5
    (3.3358, 0.2117, None),
    (8.8654, 0.4489, 1.55),
    (-9.2581, 0.1321, None),
    (32.791, 0.2302, 1.67),
    (13.3388, 0.1659, None),  # 10
    (-368.672, 0.2999, 1.67),
    (3525.728, 0.1434, None),
    (-18634.0, 0.446, 1.55),
    (-1.7949, 0.3663, None),
    (-3.32, 0.2748, 1.54),  # 15
    (1.6106, 0.2317, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.4845, None),  # 18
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
