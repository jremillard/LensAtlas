"""Miniature camera lens, 7 elements, 1.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.075  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (0.0, -0.061103, 0.0060294, -0.00074745, -5.5857e-06, -4.5038e-06, -6.4369e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-1.0, 0.20149, 0.05855, 0.023846, 0.012279, 0.0065307, 0.0038721, 0.0023366, 0.0013957, 0.00085965, 0.00050116, 0.00029685, 0.00015298, 7.2815e-05, 1.0347e-05),
    3: (0.0, 0.042441, -0.0010641, -0.00017441, 0.0010557, -0.00015477, 4.5315e-06, 4.7869e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -0.0029457, -0.0023625, 0.00067672, -0.00013647, -1.9701e-05, 2.7491e-08, 6.7518e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 0.04764, -0.0051925, 0.0008502, -0.00062514, 0.00043953, -0.00021068, 4.248e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 0.019897, 0.000639, -0.00045363, -0.00041503, 0.00010375, 7.5063e-05, 5.8349e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -0.003295, 0.0084301, -0.001731, -0.00059727, 0.00028365, 7.295e-05, -5.4818e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -0.041304, -0.018428, -0.0029775, -0.0033795, -0.0016268, -0.0008624, -0.00046615, -0.00025402, -0.0001386, -7.5183e-05, -4.0142e-05, -2.0699e-05, -1.0119e-05, -3.792e-06),
    10: (-1.0, -0.0083525, -0.034136, -0.00060833, -0.00074533, -0.00016911, -0.00012237, 2.0401e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.24245, -0.034317, 0.0070161, -0.0008647, -1.4008e-05, 6.7311e-07, 6.2125e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -0.15637, 0.030078, -0.0052156, 0.0018225, -0.00045564, 0.000144, -2.1134e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, -0.050568, 0.032793, 0.0022632, 0.0010855, 0.00013331, 2.2386e-05, 7.2288e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, -1.8787, 0.12971, 0.0047425, -0.0097474, -0.0019283, 0.0012845, -0.00037535, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -1.1782, 0.17227, -0.0050332, -0.0056976, -7.9457e-06, -1.7046e-07, -1.5115e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.27, 0.3348, 1.546),  # 1
    (0.7926, 0.6918, None),
    (2.794, 0.3704, 1.677),
    (14.0643, 0.1, None),
    (-3.0136, 0.21, 1.537),  # 5
    (3.1867, 0.1, None),
    (0.0, 0.01, None),
    (2.4425, 0.8947, 1.546),
    (-0.8911, 0.1, None),
    (-0.6751, 0.17, 1.677),  # 10
    (-1.3772, 0.402, None),
    (3.5076, 1.0918, 1.537),
    (-2.0065, 1.571, None),
    (2.074, 0.17, 1.537),
    (4.1669, 0.1, None),  # 15
    (0.0, 0.21, 1.518),
    (0.0, 0.54, None),  # 17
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
