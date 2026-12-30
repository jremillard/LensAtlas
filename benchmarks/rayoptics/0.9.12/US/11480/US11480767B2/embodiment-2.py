"""Miniature camera lens, 8 elements, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.10591, -0.0017029, 0.00046436, -0.00036938, 0.00018334, -5.591e-05, 6.1667e-06, 0.0, 0.0, 0.0),
    2: (-10.0, -0.2837, 0.3975, -0.31646, 0.1569, -0.049283, 0.0095653, -0.001048, 4.9644e-05, 0.0),
    3: (-10.0, -0.34711, 0.52988, -0.43543, 0.21729, -0.066549, 0.011796, -0.00095047, -1.3103e-05, 5.2285e-06),
    4: (-10.0, -0.33539, 0.67911, -0.72957, 0.48825, -0.21355, 0.06105, -0.010968, 0.0011182, -4.8997e-05),
    5: (-5.5463, -0.21357, 0.38867, -0.3984, 0.24468, -0.093955, 0.022213, -0.0029658, 0.00017128, 0.0),
    6: (0.83347, -0.031024, -0.022233, 0.055018, -0.06396, 0.042237, -0.016661, 0.0039061, -0.0005037, 2.7571e-05),
    7: (10.0, -0.0027092, -0.017577, 0.034889, -0.039914, 0.027198, -0.011465, 0.0029287, -0.00041655, 2.5339e-05),
    8: (10.0, -0.010715, -0.011247, 0.020078, -0.019679, 0.011294, -0.0040133, 0.00086344, -0.00010317, 5.2613e-06),
    9: (10.0, -0.031059, 0.014623, -0.010928, 0.0045547, -0.00098048, 2.9542e-05, 2.9658e-05, -5.1395e-06, 2.5819e-07),
    10: (-10.0, -0.077021, 0.092787, -0.08099, 0.039731, -0.011656, 0.0021088, -0.00023071, 1.4037e-05, -3.665e-07),
    11: (0.20989, -0.037294, 0.066178, -0.058496, 0.028063, -0.0079155, 0.0013683, -0.000143, 8.3026e-06, -2.0558e-07),
    12: (4.9608, -0.017257, 0.004696, -0.000687, -2.0578e-05, 2.6056e-05, -1.128e-06, -4.5311e-07, 5.4835e-08, -1.7952e-09),
    13: (-0.70968, -0.0092414, -0.0022314, 0.00017831, 2.8268e-05, -1.0608e-05, 1.4087e-06, -9.2211e-08, 2.97e-09, -3.772e-11),
    14: (-6.1196, 0.032148, -0.012869, 0.0024156, -0.0003037, 2.5445e-05, -1.2922e-06, 3.3221e-08, -2.1268e-10, -4.1257e-12),
    15: (-0.68978, -0.030784, 0.0058144, -0.0011325, 0.00020947, -2.383e-05, 1.5753e-06, -6.0063e-08, 1.2321e-09, -1.0558e-11),
    16: (-1.0482, -0.034332, 0.0065657, -0.0011646, 0.00014588, -1.1643e-05, 5.7726e-07, -1.7185e-08, 2.8095e-10, -1.9373e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.095, 0.993, 1.5441),  # 1
    (3.414, 0.05, None),
    (3.316, 0.35, 1.6032),
    (2.943, 0.05, None),
    (2.192, 0.31, 1.64),  # 5
    (2.85, 0.684, None),
    (15.416, 0.637, 1.5441),
    (52.658, 0.367, None),
    (46.875, 0.583, 1.551),
    (-8.685, 0.086, None),  # 10
    (-4.375, 0.534, 1.68),
    (-8.31, 0.39, None),
    (2.974, 0.624, 1.551),
    (7.15, 1.455, None),
    (-10.001, 0.5, 1.5441),  # 15
    (4.482, 0.5, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.226, None),  # 18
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))
