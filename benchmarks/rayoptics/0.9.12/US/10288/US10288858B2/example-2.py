"""Projection zoom lens with an image inside, 24 elements, 5.01 to 5.74 mm, f/2.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 34  # not given in the patent
EPD = 0.25  # no value depends on it

POSITIONS = {  # d12, d16, d22, d24, d45
    1: (4.31, 52.09, 9.4, 1.08, 1.678205),
    2: (0.11, 47.7, 14.68, 4.4, 1.649805),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17
    1: (-2.2912711, 0.00036032868, 1.7088675e-05, -1.1416377e-06, 1.820625e-08, 3.7703402e-10, -1.7095162e-11, 5.7249127e-14, 6.8472635e-15, -1.0260434e-16, -8.819088e-19, 3.0310415e-20, -8.7051173e-23, -2.8690114e-24, 2.1565712e-26, 0.0),
    2: (-1851.0395, 0.00075422512, -0.00017632704, 3.4717592e-05, -4.8647529e-06, 4.8039805e-07, -3.3713768e-08, 1.7127979e-09, -6.3790552e-11, 1.7437647e-12, -3.4579173e-14, 4.837238e-16, -4.5227263e-18, 2.5350813e-20, -6.4395922e-23, 0.0),
    9: (0.0, 0.0, -4.8747698e-05, -9.5877103e-07, 4.3856206e-07, -7.4477266e-09, -1.6563913e-09, 7.8448707e-11, 1.0898149e-12, -1.4893105e-13, 3.0169808e-15, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 4.711295e-21, -4.5332153e-05, 1.0050798e-06, 1.5474467e-07, -2.8742778e-09, -4.1544197e-10, -4.6133847e-13, 7.7799274e-13, 5.5385687e-15, -6.2417849e-16, 0.0, 0.0, 0.0, 0.0, 0.0),
    23: (0.0, -8.9977541e-20, 1.7904292e-05, -5.5251603e-07, -5.1436483e-08, -5.961245e-09, 5.0621949e-10, 1.6210119e-11, -2.2466291e-12, 2.9799219e-14, 3.8697521e-15, -1.5654083e-16, -2.6031413e-18, 1.982051e-19, 4.9078184e-22, -8.2594729e-23),
    24: (0.0, -5.4377427e-20, 2.4405835e-05, -1.0218578e-06, 1.3564014e-08, -3.8700229e-09, -3.3055796e-11, 2.264338e-11, -1.9703502e-13, -4.3810046e-14, 4.3052283e-16, 4.3734812e-17, -2.9203415e-19, -2.2613412e-20, 6.4484623e-23, 4.7648289e-24),
}  # fmt: skip


def rows(d12, d16, d22, d24, d45):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (-29.4585, 4.13, 1.491),  # 1
        (-2492.2423, 6.3937, None),
        (71.7237, 2.9137, 1.8515),
        (29.9559, 10.6387, None),
        (108.1162, 2.1004, 1.83481),  # 5
        (20.662, 12.1807, None),
        (-92.1384, 1.6009, 1.55032),
        (378.6657, 2.7362, None),
        (43.2651, 3.9999, 1.497),
        (40.7953, 2.6336, None),  # 10
        (1565.1006, 3.3896, 1.84666),
        (-256.9553, d12, None),
        (240.4734, 5.0003, 1.59522),
        (-71.3812, 0.3991, None),
        (143.7286, 3.0663, 1.497),  # 15
        (-201.9892, d16, None),
        (72.4159, 11.8092, 1.59522),
        (-54.204, 0.4554, None),
        (81.5854, 15.0092, 1.59522),
        (-32.3397, 2.9407, 1.76182),  # 20
        (33.7812, 11.2837, 1.497),
        (-282.3515, d22, None),
        (-37.7982, 4.5822, 1.84666),
        (-36.6855, d24, None),
        (134.0363, 14.912, 2.00178),  # 25
        (-121.6346, 24.3251, 1.95375),
        (-238.1156, 24.8503, None),
        (129.9653, 2.999, 1.741),
        (32.766, 17.5209, 1.69895),
        (247.6037, 65.6077, None),  # 30
        (98.0703, 10.1673, 1.84666),
        (-253.9366, 50.0622, None),
        (26.9766, 2.5148, 1.7645),
        (43.1995, 0.7055, None),
        (33.8464, 1.6955, 1.54814),  # 35
        (18.7407, 9.9675, None),
        (-20.2502, 1.8592, 1.80518),
        (97.8931, 3.8648, 1.53775),
        (-26.7859, 0.396, None),
        (114.2982, 4.7411, 1.497),  # 40
        (-27.9488, 28.8959, None),
        (67.4869, 8.4171, 1.89286),
        (-222.4731, 13.1, None),
        (0.0, 32.3, 1.51633),
        (0.0, d45, None),  # 45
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
print(json.dumps(out))
