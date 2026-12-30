"""Miniature camera lens, 6 elements, f/1.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (-0.945838, 0.0066281, 0.0038943, -0.0053835, 0.0061991, -0.0047293, 0.0023767, -0.00075557, 0.00013774, -1.11e-05, 4.3292e-09, -8.0702e-09, -1.4443e-09, 1.9783e-10, 3.7562e-10),
    2: (12.4489, -0.028338, 0.015114, -0.0040317, -0.0026481, 0.0040163, -0.0025683, 0.00091316, -0.0001767, 1.4637e-05, 9.1733e-08, 2.029e-08, -1.2526e-09, -1.8167e-09, -5.6556e-10),
    3: (12.9257, -0.050424, 0.031016, -0.011342, 0.003287, -0.002135, 0.0014864, -0.0005221, 7.5563e-05, -1.5372e-06, 1.2326e-08, 9.1359e-08, -2.5162e-09, -7.0864e-09, -1.5859e-09),
    4: (3.1156, -0.04018, 0.01216, 0.037931, -0.10393, 0.14466, -0.12214, 0.061983, -0.017338, 0.0020613, 1.6871e-06, 1.3675e-06, -1.0977e-06, -1.1217e-07, 1.1474e-07),
    5: (21.6696, -0.038654, 0.042874, -0.20608, 0.63574, -1.3737, 2.0904, -2.2639, 1.7409, -0.93055, 0.3261, -0.063385, 0.0019209, 0.0017201, -0.00024846),
    6: (1766.39, -0.019968, -0.092689, 0.48507, -1.5092, 3.1082, -4.4709, 4.6088, -3.4475, 1.8738, -0.73233, 0.20044, -0.036453, 0.0039558, -0.00019375),
    7: (196.458, -0.060412, -0.0093249, 0.06169, -0.082719, 0.039465, 0.033588, -0.071627, 0.059349, -0.029554, 0.0095762, -0.0020389, 0.00027594, -2.1575e-05, 7.4322e-07),
    8: (-22.839, -0.064155, -0.048144, 0.13253, -0.18275, 0.16866, -0.10794, 0.048639, -0.015504, 0.0034888, -0.00054817, 5.8603e-05, -4.0437e-06, 1.614e-07, -2.8052e-09),
    9: (-4.26928, 0.01343, -0.048869, 0.051196, -0.041332, 0.023805, -0.0097736, 0.0028827, -0.00061413, 9.434e-05, -1.0324e-05, 7.8346e-07, -3.9112e-08, 1.1538e-09, -1.5235e-11),
    10: (0.655791, 0.050164, -0.022839, 0.012735, -0.0089829, 0.0048619, -0.001807, 0.00046608, -8.4918e-05, 1.1008e-05, -1.0089e-06, 6.3857e-08, -2.6531e-09, 6.506e-11, -7.1307e-13),
    11: (-20.0724, -0.095719, 0.025124, -0.0021138, -0.0017777, 0.0012158, -0.00040629, 8.5384e-05, -1.2131e-05, 1.1997e-06, -8.3027e-08, 3.9539e-09, -1.2369e-10, 2.2914e-12, -1.9071e-14),
    12: (-2.8329, -0.0997, 0.045055, -0.0163, 0.0045232, -0.00094856, 0.00014993, -1.7894e-05, 1.6099e-06, -1.0819e-07, 5.3272e-09, -1.8588e-10, 4.3366e-12, -6.048e-14, 3.805e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.524, 1.051, 1.5444),  # 1
    (9.056, 0.119, None),
    (8.597, 0.462, 1.67),
    (3.982, 0.286, None),
    (7.196, 0.799, 1.5444),  # 5
    (-158.825, 0.456, None),
    (-24.834, 0.615, 1.5661),
    (13.872, 0.353, None),
    (5.466, 0.767, 1.5444),
    (-6.123, 0.571, None),  # 10
    (30.643, 0.598, 1.5346),
    (2.144, 0.595, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.529, None),  # 14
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
