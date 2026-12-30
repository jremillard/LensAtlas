"""Miniature camera lens, 7 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    2: (0.0093, -0.0040336, 0.037352, -0.20137, 0.67647, -1.4992, 2.277, -2.4261, 1.8333, -0.9812, 0.36637, -0.0922, 0.014621, -0.0012738, 4.2924e-05),
    3: (-0.3701, -0.013089, -0.037106, 0.24404, -0.97902, 2.5773, -4.6541, 5.9325, -5.4219, 3.5668, -1.675, 0.54792, -0.11866, 0.015298, -0.00088916),
    4: (0.5829, -0.044854, 0.037536, -0.29341, 1.496, -4.855, 10.784, -16.859, 18.814, -15.035, 8.5272, -3.3468, 0.86324, -0.13147, 0.0089458),
    5: (-0.367, -0.018007, -0.12054, 1.1579, -6.6774, 25.253, -65.255, 118.63, -154.13, 143.69, -95.314, 43.888, -13.329, 2.4003, -0.19407),
    6: (0.0, 0.0020556, -0.010904, -0.05568, 0.2312, -0.44765, 0.075897, 1.6426, -4.1951, 5.6144, -4.722, 2.5765, -0.88757, 0.17562, -0.015209),
    7: (0.0, 0.023778, -0.27331, 1.4418, -5.2947, 13.503, -24.568, 32.383, -31.143, 21.813, -10.988, 3.8719, -0.90451, 0.12569, -0.0078527),
    8: (0.0, -0.047544, -0.066518, 0.074301, 0.20797, -0.99669, 1.9079, -2.0559, 1.1733, -0.078485, -0.40596, 0.32197, -0.12205, 0.024216, -0.0020203),
    9: (0.0, -0.038597, -0.059819, 0.13013, -0.20169, 0.23443, -0.20501, 0.13326, -0.063186, 0.021318, -0.0048981, 0.00070809, -5.5241e-05, 1.5781e-06, 0.0),
    10: (6.7032, 0.049116, -0.072803, 0.035351, 0.12307, -0.39054, 0.5899, -0.57085, 0.38073, -0.17918, 0.059463, -0.013616, 0.0020461, -0.00018136, 7.1767e-06),
    11: (0.0, -0.23279, 0.11038, 0.14509, -0.38666, 0.4561, -0.34992, 0.18905, -0.073785, 0.020881, -0.0042369, 0.00059949, -5.6063e-05, 3.11e-06, -7.7411e-08),
    12: (-1.0, -0.1497, 0.091208, -0.079189, 0.05394, -0.026329, 0.0088937, -0.0020817, 0.00034172, -3.9576e-05, 3.2106e-06, -1.7777e-07, 6.3508e-09, -1.302e-10, 1.1347e-12),
    13: (-81.0124, 0.25133, -0.30601, 0.22186, -0.1124, 0.04085, -0.010833, 0.0021171, -0.00030572, 3.2473e-05, -2.5023e-06, 1.3604e-07, -4.9483e-09, 1.0813e-10, -1.0741e-12),
    14: (0.0, -0.12807, 0.030841, 0.0072687, -0.0052344, 0.0010993, -7.7169e-05, -1.0879e-05, 3.2857e-06, -3.9552e-07, 2.8661e-08, -1.3372e-09, 3.9554e-11, -6.7856e-13, 5.1613e-15),
    15: (-1.0, -0.14011, 0.054521, -0.01755, 0.0054142, -0.0015103, 0.00032938, -5.2303e-05, 5.942e-06, -4.8093e-07, 2.7479e-08, -1.0827e-09, 2.7989e-11, -4.2732e-13, 2.9207e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.5925, None),  # 1
    (2.0808, 0.894, 1.5),
    (6.2602, 0.1931, None),
    (6.3988, 0.2519, 1.67),
    (5.0168, 0.2628, None),  # 5
    (500.0, 0.4612, 1.54),
    (-9.1806, 0.1894, None),
    (25.2848, 0.2539, 1.67),
    (10.6065, 0.5043, None),
    (-6.7351, 0.551, 1.57),  # 10
    (11.2243, 0.0455, None),
    (1.4919, 0.4079, 1.54),
    (5.3152, 0.9542, None),
    (-392.3672, 0.3156, 1.54),
    (2.2764, 0.3039, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.2824, None),  # 17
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
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
