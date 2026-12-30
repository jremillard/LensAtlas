"""Wide-angle lens, 7 elements, 2.351 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.34516, -0.34278, 0.32875, -0.17876, -0.011207, 0.095189, -0.065675, 0.019131, -0.0020624),
    2: (0.0, 0.49088, -0.015136, -0.93764, 1.9897, 7.416, -38.702, 72.032, -61.833, 19.852),
    4: (0.0, -0.10783, 1.2138, -19.423, 159.81, -803.12, 2493.0, -4677.2, 4864.7, -2158.1),
    5: (0.0, 0.37764, -2.076, 4.2968, -2.5229, -14.446, 47.07, -66.696, 47.977, -14.361),
    6: (0.0, 0.52223, -2.313, 6.0422, -11.39, 14.298, -11.324, 5.4666, -1.4816, 0.17473),
    7: (2.7404, 0.24426, -1.3332, 4.257, -8.9332, 11.692, -9.5868, 4.8476, -1.3922, 0.17619),
    8: (0.0, 0.11239, -1.5765, 4.6738, -7.8808, 8.1106, -5.1009, 1.8828, -0.36599, 0.02751),
    9: (0.0, 0.012084, -0.77159, 2.0069, -2.8032, 2.4407, -1.3531, 0.46224, -0.088468, 0.0072423),
    10: (0.0, 0.064787, 0.0010233, -0.19626, 0.24698, -0.14241, 0.041797, -0.0057251, 0.00036711, -3.6564e-05),
    11: (-7.7602, -0.091827, 0.33732, -0.56377, 0.47608, -0.24422, 0.085275, -0.021552, 0.0036845, -0.00030424),
    12: (0.0, 0.052524, -0.032997, -0.11533, 0.11184, -0.038703, 0.0016781, 0.0024535, -0.00062896, 4.8224e-05),
    13: (0.0, 0.097923, -0.2319, 0.15241, -0.056389, 0.01232, -0.0015144, 8.587e-05, -1.2844e-08, -1.5227e-07),
    14: (-7.7253, -0.0082493, -0.19926, 0.18066, -0.08173, 0.022432, -0.0038823, 0.00041515, -2.5153e-05, 6.6296e-07),
    15: (-1.8385, -0.24621, 0.11084, -0.031736, 0.0053359, -0.00024378, -9.1668e-05, 1.9862e-05, -1.637e-06, 5.0788e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-11.56118, 0.33, 1.5438),  # 1
    (2.85225, 0.655, None),
    (0.0, 0.079, None),
    (44.72884, 0.63, 1.5438),
    (-1.65283, 0.045, None),  # 5
    (-12.46087, 0.646, 1.5438),
    (-2.4872, 0.083, None),
    (5.20974, 0.26, 1.67),
    (2.38487, 0.463, None),
    (203.25276, 0.78, 1.5438),  # 10
    (-1.50071, 0.05, None),
    (5.89584, 0.38, 1.67),
    (2.72926, 0.275, None),
    (2.22635, 0.38, 1.661),
    (1.15972, 0.6, None),  # 15
    (0.0, 0.21, 1.5168),
    (0.0, 0.178, None),  # 17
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
