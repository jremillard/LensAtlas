"""Miniature camera lens, 7 elements, 4.24 mm, f/1.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.8198, 0.0106, -0.00944, 0.00244, -0.000984, -0.00393, 0.00406, -0.000824, -0.000192, 5.14e-05),
    2: (-11.6503, 0.0557, -0.226, 0.337, -0.398, 0.386, -0.261, 0.112, -0.0273, 0.0028),
    3: (-8.0571, 0.0725, -0.163, 0.196, -0.209, 0.208, -0.122, 0.0277, 0.00402, -0.00229),
    4: (4.2799, -0.0641, 0.0591, -0.317, 0.93, -1.42, 1.24, -0.633, 0.173, -0.0197),
    5: (0.0, -0.0945, 0.167, -0.535, 1.48, -2.39, 2.24, -1.22, 0.357, -0.0431),
    6: (-3.8276, -0.0284, 0.0381, 0.0949, -0.372, 0.738, -0.942, 0.739, -0.315, 0.0552),
    7: (0.0, -0.0549, -0.0299, 4.04e-05, -0.00866, 0.0772, -0.162, 0.163, -0.072, 0.0109),
    8: (-99.0, -0.0153, -0.205, 0.654, -1.58, 2.36, -2.2, 1.25, -0.398, 0.0533),
    9: (0.0, -0.0114, -0.133, 0.38, -0.619, 0.557, -0.29, 0.0884, -0.0147, 0.000932),
    10: (-99.0, -0.0581, -0.171, 0.44, -0.554, 0.412, -0.187, 0.0506, -0.00744, 0.000448),
    11: (-0.9934, 0.0322, -0.229, 0.342, -0.352, 0.235, -0.101, 0.0265, -0.00383, 0.000232),
    12: (0.0, 0.0582, -0.0252, -0.021, 0.018, -0.00619, 0.00109, -7.64e-05, -2.07e-06, 3.93e-07),
    13: (-4.2176, -0.457, 0.409, -0.271, 0.123, -0.0365, 0.00689, -0.000803, 5.25e-05, -1.48e-06),
    14: (-4.2473, -0.237, 0.189, -0.112, 0.0449, -0.0115, 0.00189, -0.000192, 1.1e-05, -2.72e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.0502, 0.4319, 1.54),  # 1
    (2.0198, 0.1007, None),
    (1.8723, 0.6567, 1.55),
    (13.5668, 0.034, None),
    (8.1705, 0.21, 1.67),  # 5
    (3.5876, 0.373, None),
    (9.067, 0.3092, 1.55),
    (42.4376, 0.251, None),
    (-13.9806, 0.3349, 1.67),
    (33.8672, 0.2191, None),  # 10
    (2.7661, 0.7118, 1.55),
    (14.8553, 0.26, None),
    (1.3909, 0.3075, 1.54),
    (0.8923, 0.7843, None),
    (0.0, 0.2495, 1.52),  # 15
    (0.0, 0.106, None),  # 16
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
