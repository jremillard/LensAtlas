"""Miniature camera lens, 8 elements, 9.69 mm, f/2.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.48  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0402, 0.00011942, -0.00067666, 0.00056186, -0.00020944, 2.6044e-06, 2.3769e-05, -8.1437e-06, 1.1591e-06, -6.3994e-08),
    2: (12.4313, -0.0098602, 0.012804, -0.0079057, 0.0023723, 0.00016577, -0.0003371, 9.7591e-05, -1.2181e-05, 5.769e-07),
    3: (24.7006, -0.0081278, 0.013679, -0.0074155, 0.0017244, 0.00054151, -0.00046174, 0.00012143, -1.4593e-05, 6.7847e-07),
    4: (1.5421, -0.0018641, 0.0093424, -0.0091828, 0.0089103, -0.0056008, 0.0023005, -0.00058073, 8.0646e-05, -4.6785e-06),
    5: (16.5371, -0.009823, 0.0024313, 7.7422e-05, 0.0013752, -0.0011518, 0.00053967, -0.00014554, 2.03e-05, -1.1084e-06),
    6: (16.971, -0.009209, -0.002576, 0.0094484, -0.010151, 0.0076621, -0.0036443, 0.0010518, -0.00016822, 1.1491e-05),
    7: (-2.5744, -0.012776, -0.011012, 0.0050489, 0.00071649, -0.0020527, 0.0012339, -0.0003903, 6.5176e-05, -4.5771e-06),
    8: (-2.304, -0.014519, -0.0051475, -0.0057851, 0.0086726, -0.0051727, 0.0017878, -0.00037261, 4.3024e-05, -2.1564e-06),
    9: (-18.9298, -0.025878, 0.0051812, -0.0022832, -0.0013759, 0.0024902, -0.0014782, 0.00044826, -7.0335e-05, 4.5068e-06),
    10: (-39.3624, -0.031408, 0.008999, -0.0046536, 0.0020787, -0.00071252, 0.00014197, -1.2061e-05, -4.2943e-07, 1.1292e-07),
    11: (-48.1524, -0.03043, -0.00068702, 0.0017409, -0.0013947, 0.00067198, -0.0002093, 3.91e-05, -3.9551e-06, 1.6985e-07),
    12: (10.7656, -0.025908, 0.0014435, -5.4139e-05, 0.00020772, -0.00010731, 2.7101e-05, -3.5388e-06, 2.2783e-07, -5.7297e-09),
    13: (-0.1173, -0.025171, -0.0076268, 0.0032137, -0.0008469, 0.0001627, -2.1209e-05, 1.7971e-06, -8.831e-08, 1.867e-09),
    14: (-40.966, -0.00358, -0.012117, 0.0044444, -0.0010182, 0.00015554, -1.4939e-05, 8.5304e-07, -2.6389e-08, 3.4048e-10),
    15: (-1.0219, -0.0088198, 0.00086435, -2.9057e-05, 1.1621e-05, -1.8511e-06, 1.2059e-07, -3.6873e-09, 4.8485e-11, -1.5975e-13),
    16: (-73.874, -0.015265, 0.0014737, -7.5352e-05, 8.5998e-06, -1.7673e-06, 1.8621e-07, -1.0085e-08, 2.7559e-10, -3.0095e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.8406, 1.3243, 1.55),  # 1
    (14.7127, 0.05, None),
    (23.9909, 0.33, 1.68),
    (6.1995, 0.3727, None),
    (9.2563, 0.4675, 1.55),  # 5
    (10.567, 0.526, None),
    (13.6563, 0.33, 1.57),
    (10.3171, 0.1241, None),
    (14.2333, 0.3937, 1.68),
    (20.9089, 0.6489, None),  # 10
    (20.9268, 0.33, 1.57),
    (51.5438, 0.8857, None),
    (7.006, 0.3734, 1.55),
    (7.47, 1.547, None),
    (-3.9992, 0.4317, 1.54),  # 15
    (-25.8154, 0.3639, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.7503, None),  # 18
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
