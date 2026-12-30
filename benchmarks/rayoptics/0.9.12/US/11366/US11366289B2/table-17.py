"""Miniature camera lens, 7 elements, 5.17 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.6513, -0.018247, -0.0025532, -0.0010227, 0.0035952, -0.0037522, 0.0019498, -0.00055656, 8.5678e-05, -5.5966e-06),
    2: (-0.6596, -0.041506, -0.0049553, -0.010497, 0.019252, -0.015489, 0.0075764, -0.0022183, 0.00035454, -2.3634e-05),
    3: (-0.0132, -0.016877, -0.010143, -0.0029986, 0.005892, -0.0039555, 0.0021445, -0.00075689, 0.00013898, -9.9997e-06),
    4: (81.3379, -0.0049856, 0.012955, -0.034369, 0.033478, -0.018809, 0.0065737, -0.0014178, 0.00017302, -9.0983e-06),
    5: (-0.0177, -0.05924, 0.037779, -0.050358, 0.047599, -0.029106, 0.011384, -0.002796, 0.00040081, -2.5871e-05),
    6: (-0.0042, -0.065853, 0.026093, -0.015695, 0.0026878, 0.005144, -0.0052261, 0.0022226, -0.00046284, 3.8719e-05),
    7: (99.0, -0.017867, 0.016134, -0.026067, 0.023463, -0.011999, 0.0027844, 0.00013112, -0.00020855, 3.148e-05),
    8: (-1.7798, -0.040067, 0.022256, -0.019524, 0.015176, -0.0086793, 0.0035702, -0.00098564, 0.00015558, -1.0217e-05),
    9: (-1.0168, 0.016273, 0.0019599, -0.0034635, 0.0056924, -0.0038816, 0.0016128, -0.00040259, 5.4169e-05, -3.0295e-06),
    10: (-0.7181, -0.023915, 0.019187, -0.0057732, 0.00063874, 0.00049534, -0.00031152, 8.9504e-05, -1.2986e-05, 7.3841e-07),
    11: (-1.465, -0.033687, 0.015491, -0.0094744, 0.00331, -0.00075329, 0.00011062, -9.9092e-06, 4.9133e-07, -1.0358e-08),
    12: (-1.4086, 0.01019, -0.0080708, 0.00049968, 0.00030672, -9.7955e-05, 1.4921e-05, -1.3298e-06, 6.528e-08, -1.344e-09),
    13: (-1.1584, -0.12654, 0.03563, -0.0084905, 0.0016842, -0.00023561, 2.1242e-05, -1.1781e-06, 3.7078e-08, -5.1502e-10),
    14: (-1.0196, -0.13694, 0.043092, -0.011391, 0.0022244, -0.00030529, 2.8144e-05, -1.6374e-06, 5.3872e-08, -7.6025e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.0594, 0.4029, 1.55),  # 1
    (2.8561, 0.2006, None),
    (3.1968, 0.8723, 1.55),
    (-20.2481, 0.0494, None),
    (2.9675, 0.308, 1.67),  # 5
    (2.0636, 0.6605, None),
    (130.3886, 0.7012, 1.55),
    (-4.8726, 0.2614, None),
    (-1.8872, 0.5132, 1.68),
    (-2.7756, 0.05, None),  # 10
    (2.0866, 0.5287, 1.55),
    (2.7346, 0.6817, None),
    (1.8493, 0.5227, 1.54),
    (1.4607, 0.4443, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.84, None),  # 16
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
