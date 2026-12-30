"""Miniature camera lens, 7 elements, 6.1 mm, f/1.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0622, 0.00046413, 0.0026141, -0.0034738, 0.0025956, -0.0006824, -0.00037524, 0.00033468, -9.8531e-05, 1.0225e-05),
    2: (-31.8419, -0.019217, 0.010182, 0.014436, -0.034874, 0.036627, -0.023042, 0.0087239, -0.0018237, 0.00016148),
    3: (23.5365, -0.026508, 0.024452, 0.0070762, -0.035434, 0.043648, -0.030693, 0.012983, -0.0030321, 0.00030095),
    4: (2.4344, -0.0031104, 0.010193, 0.02564, -0.073084, 0.1009, -0.0845, 0.043068, -0.012196, 0.0014751),
    5: (99.0, -0.028212, 0.018972, -0.03463, 0.042671, -0.035871, 0.019073, -0.0059096, 0.00096248, -6.5265e-05),
    6: (-99.0, -0.047416, 0.053464, -0.078413, 0.088784, -0.071626, 0.040114, -0.014723, 0.0032503, -0.00032698),
    7: (-99.0, -0.058826, 0.061106, -0.096183, 0.11431, -0.1008, 0.061493, -0.024218, 0.0054881, -0.00053387),
    8: (99.0, -0.044836, 0.024313, -0.026309, 0.01694, -0.0067531, 0.00087058, 0.00043898, -0.00020505, 2.6587e-05),
    9: (-32.6517, -0.057739, 0.023713, -0.0085196, -0.00025302, 0.0011548, -0.00036504, 3.4067e-05, 3.2997e-06, -5.6041e-07),
    10: (-34.4458, -0.075055, 0.030133, -0.011357, 0.003141, -0.00072214, 0.00015841, -2.5338e-05, 2.2285e-06, -7.9057e-08),
    11: (-1.0, -0.028854, -0.001895, 0.0017685, -0.00065785, 0.00013304, -1.4668e-05, 8.9146e-07, -2.779e-08, 3.1723e-10),
    12: (2.7003, 0.011802, -0.012701, 0.0042365, -0.00090173, 0.0001283, -1.1771e-05, 6.5954e-07, -2.0419e-08, 2.6694e-10),
    13: (-3.5156, -0.020975, 5.6114e-05, 0.0016178, -0.00034886, 3.6357e-05, -2.2124e-06, 8.0623e-08, -1.6413e-09, 1.4423e-11),
    14: (25.0583, -0.013186, 0.0012591, 7.6555e-05, -4.1974e-05, 5.4278e-06, -3.6727e-07, 1.4189e-08, -2.9469e-10, 2.5367e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.3071, 0.8872, 1.55),  # 1
    (9.2842, 0.0808, None),
    (11.2802, 0.3, 1.68),
    (5.3797, 0.4179, None),
    (-38.1262, 0.3, 1.68),  # 5
    (71.6593, 0.1152, None),
    (16.341, 0.4543, 1.55),
    (700.0, 0.5577, None),
    (7.619, 0.45, 1.57),
    (7.2693, 0.5695, None),  # 10
    (3.4909, 0.6572, 1.55),
    (26.7866, 0.9663, None),
    (-2.4262, 0.5655, 1.54),
    (25.0652, 0.1836, None),
    (0.0, 0.21, 1.51),  # 15
    (0.0, 0.3848, None),  # 16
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
