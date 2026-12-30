"""Miniature camera lens, 7 elements, 3.997 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (6.9421, -0.013461, -0.0025937, -0.0082882, 0.0084379, -0.00095093, -0.0026004, 0.0039012),
    2: (-2.0977, -0.016744, -0.011912, -0.0029855, -0.0036205, 0.0071631, 0.001856, 0.016936),
    3: (-1.8143, -0.020723, -0.012439, 0.0037039, -0.0056531, -0.0058851, -0.0089551, 0.037795),
    4: (-24050000.0, -0.027522, 0.010738, -0.012527, -0.0059476, -0.012973, 0.002727, 0.012274),
    5: (0.0, 0.009497, 0.0027762, 0.0095372, -0.0066169, -0.0069962, -0.0035436, -0.0019739),
    6: (0.0, 0.001213, 0.0092987, -5.6942e-05, 0.014849, -0.00063576, -0.014725, 0.0010489),
    7: (26.254, -0.10574, -0.015424, -0.0026314, 0.013541, 0.0049997, 0.0010735, 0.0011383),
    8: (8.5442, -0.07414, 0.0013392, 0.00057287, -0.00059022, 0.000147, 0.0, 0.0),
    9: (-137.81, 0.0077975, 0.012616, -0.0061366, 0.00014893, 0.00041654, 3.0907e-06, -1.9073e-05),
    10: (-2.7131, -0.05574, 0.015556, -0.0011129, 0.00047475, 2.4157e-05, 8.8055e-06, 3.6536e-06),
    11: (9.7709, -0.029619, 0.0016747, 9.938e-05, -9.7626e-07, 6.4499e-06, 9.0311e-07, -1.3844e-07),
    12: (0.38445, 0.00029687, 6.7358e-05, -1.2759e-06, -4.6971e-06, -1.1562e-07, -2.4007e-08, 1.8108e-09),
    13: (-3.8586, -0.00054515, 0.00011712, 1.9978e-05, 3.746e-06, 8.5816e-08, -2.5642e-08, -7.4385e-09),
    14: (-3.9758, -0.014619, 0.0018967, -0.00015326, 7.1239e-06, 7.7675e-08, 6.9507e-09, 8.4541e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.326, 0.186, 1.7521),  # 1
    (3.7749, 0.041, None),
    (2.5747, 0.451, 1.5441),
    (341.2161, 0.031, None),
    (2.5477, 0.314, 1.6713),  # 5
    (2.5215, 0.435, None),
    (16.769, 0.483, 1.6713),
    (4.9959, 0.362, None),
    (-14.9034, 1.081, 1.5441),
    (-1.2449, 0.021, None),  # 10
    (7.9364, 0.644, 1.5441),
    (5.4817, 0.103, None),
    (4.5354, 0.573, 1.5441),
    (1.304, 1.182, None),
    (0.0, 0.216, 1.5168),  # 15
    (0.0, 0.158656, None),  # 16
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
