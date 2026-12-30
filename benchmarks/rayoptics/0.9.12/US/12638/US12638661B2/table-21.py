"""Miniature camera lens, 6 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (-0.933071, 0.0076242, 0.0042196, -0.0053225, 0.006206, -0.0047298, 0.002372, -0.00075628, 0.00013808, -1.1204e-05, -2.3671e-08, -1.8482e-08, -3.9873e-09, -4.841e-10, 8.6976e-10),
    2: (14.6342, -0.026161, 0.014548, -0.0042172, -0.0026146, 0.0040081, -0.002567, 0.00091506, -0.00017835, 1.4339e-05, -2.2422e-07, 2.7989e-08, -5.1919e-08, 1.1986e-08, 9.9401e-09),
    3: (10.7858, -0.053423, 0.03185, -0.01152, 0.003212, -0.002126, 0.0014742, -0.00052396, 7.0687e-05, 1.5493e-06, -8.7581e-07, 7.1852e-08, 6.0609e-08, 2.1992e-08, 2.1963e-09),
    4: (3.72415, -0.035577, 0.011799, 0.03798, -0.10367, 0.14461, -0.1222, 0.061981, -0.017336, 0.0020545, -5.7458e-07, 1.0796e-06, 1.5461e-06, 1.4101e-07, -3.1784e-07),
    5: (-3.86271, -0.03241, 0.043323, -0.206, 0.63567, -1.3736, 2.0903, -2.2639, 1.741, -0.93057, 0.32611, -0.063379, 0.0019166, 0.0017196, -0.00024816),
    6: (145993.0, -0.022508, -0.09359, 0.4846, -1.5092, 3.1083, -4.4709, 4.6088, -3.4475, 1.8738, -0.73233, 0.20044, -0.036453, 0.0039558, -0.00019375),
    7: (-53.4546, -0.059176, -0.0090765, 0.061758, -0.082673, 0.03949, 0.033595, -0.071626, 0.059349, -0.029554, 0.0095762, -0.0020389, 0.00027594, -2.1575e-05, 7.4316e-07),
    8: (-316.031, -0.065259, -0.047807, 0.13271, -0.18274, 0.16866, -0.10794, 0.048639, -0.015504, 0.0034888, -0.00054817, 5.8603e-05, -4.0437e-06, 1.6141e-07, -2.8051e-09),
    9: (-0.0444577, 0.012468, -0.048057, 0.051248, -0.041332, 0.023804, -0.0097736, 0.0028827, -0.00061413, 9.434e-05, -1.0324e-05, 7.8344e-07, -3.9114e-08, 1.1543e-09, -1.5244e-11),
    10: (-3.57787, 0.052126, -0.023107, 0.012703, -0.0089842, 0.004862, -0.001807, 0.00046608, -8.4918e-05, 1.1008e-05, -1.0089e-06, 6.3857e-08, -2.6531e-09, 6.506e-11, -7.1304e-13),
    11: (-4.92764, -0.097831, 0.025162, -0.0021157, -0.0017776, 0.0012157, -0.00040629, 8.5384e-05, -1.2131e-05, 1.1997e-06, -8.3027e-08, 3.9539e-09, -1.2368e-10, 2.2913e-12, -1.9068e-14),
    12: (-2.28241, -0.098772, 0.045226, -0.0163, 0.0045232, -0.00094857, 0.00014993, -1.7894e-05, 1.6099e-06, -1.0819e-07, 5.3272e-09, -1.8588e-10, 4.3366e-12, -6.0482e-14, 3.8026e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.45, 0.926, 1.5444),  # 1
    (10.111, 0.146, None),
    (7.098, 0.328, 1.67),
    (3.886, 0.511, None),
    (14.135, 0.549, 1.5444),  # 5
    (660.865, 0.376, None),
    (-18.286, 0.553, 1.5661),
    (13.93, 0.344, None),
    (3.832, 0.731, 1.5444),
    (-9.149, 0.463, None),  # 10
    (2.883, 0.666, 1.5346),
    (1.466, 0.71, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.489, None),  # 14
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
