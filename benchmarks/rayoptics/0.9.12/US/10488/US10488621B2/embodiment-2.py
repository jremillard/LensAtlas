"""Miniature camera lens, 7 elements, 4.07 mm, f/1.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.17516, 0.0089925, 0.0081218, -0.0027584, 0.00037379, 0.001597, 0.00081469, -0.00071335),
    2: (-99.891, -0.0025681, -0.002151, 0.0062694, 0.00096733, -0.004016, -0.0015158, 0.0019369),
    3: (-24.107, -0.022231, -0.00056579, 0.0031453, -0.0044188, 0.0015084, 0.00066329, 0.00042455),
    4: (-3.9771, -0.0052815, -0.0068634, 0.0042128, -0.0013875, -0.0031752, -0.0029619, 0.005338),
    5: (16.417, -0.0031324, -0.045453, -0.026225, 0.00015531, 0.0050225, -0.0032907, 0.004788),
    6: (27.935, -0.0098707, -0.03553, -0.0055336, 0.0053807, 0.0046307, 0.001549, -0.0016419),
    7: (2.7881, -0.064856, 0.0107, 0.0038566, 1.314e-05, -7.727e-05, 8.9777e-05, 7.5719e-06),
    8: (-100.0, -0.062228, 0.0027031, 0.00015497, -0.00087254, -0.00018351, 0.00018588, 0.00014608),
    9: (-65.88, -0.034593, 0.0015312, 0.0014072, -0.0013479, -0.00015327, 4.0162e-05, 1.7712e-05),
    10: (-3.3268, -0.051546, 0.018999, 6.7281e-05, -0.00015358, -5.3366e-05, -1.7899e-06, -4.4816e-06),
    11: (3.1302, -0.013245, -0.00034202, 3.1754e-05, 7.2669e-06, 3.8101e-06, 1.0215e-06, 3.0686e-08),
    12: (-43.045, -0.011535, 0.00018528, 2.9227e-05, 6.4149e-07, -1.2239e-06, -6.302e-08, 7.5898e-08),
    13: (-0.20472, 0.0026836, 0.0026988, 3.7093e-05, -1.3649e-05, -6.9784e-07, 2.0048e-08, 9.9916e-09),
    14: (-15.25, -0.023547, 0.0035496, -0.00048169, 1.9655e-05, 1.0064e-06, 1.803e-08, -4.3238e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.998, 0.596, 1.5441),  # 1
    (9.101, 0.033, None),
    (5.116, 0.325, 1.651),
    (3.217, 0.559, None),
    (-4.947, 0.222, 1.6422),  # 5
    (-7.816, 0.033, None),
    (7.527, 0.447, 1.7183),
    (60.47, 0.519, None),
    (-21.698, 0.649, 1.5352),
    (-1.318, 0.041, None),  # 10
    (-5.128, 0.448, 1.5855),
    (-12.619, 0.359, None),
    (-2.914, 0.3, 1.5352),
    (2.42, 0.5, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.2, None),  # 16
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
