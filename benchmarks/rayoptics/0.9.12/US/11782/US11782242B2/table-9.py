"""Miniature camera lens, 8 elements, 6.53 mm, f/1.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.00057497, 0.00014003, -1.3795e-05, 6.8349e-06, -3.523e-06, 1.2634e-06, -3.1263e-07, 0.0, 0.0),
    2: (0.0, -0.0068698, 0.0045026, -0.0021725, 0.00072742, -0.00014916, 1.3192e-05, 0.0, 0.0, 0.0),
    3: (0.0, -0.023347, 0.010847, -0.0028434, 6.642e-05, 0.00026099, -8.7151e-05, 1.0187e-05, 0.0, 0.0),
    4: (0.0, -0.017689, 0.010922, -0.0053569, 0.0031533, -0.0014921, 0.00040639, -3.672e-05, -2.3346e-06, 0.0),
    5: (-35.2643, 0.00057878, -0.0040609, 0.0094945, -0.01525, 0.015469, -0.0096211, 0.0036372, -0.0007562, 6.6218e-05),
    6: (0.0, -0.0050896, -0.0024613, 0.0002149, -0.00017633, 0.00066295, -0.00063057, 0.0003249, -7.5412e-05, 6.1102e-06),
    7: (0.0, -0.0077614, -0.010186, 0.0081059, -0.0083873, 0.0041834, -0.00068108, -0.00033769, 0.00018545, -2.7372e-05),
    8: (0.0, 0.012285, -0.060786, 0.065698, -0.051861, 0.028168, -0.010454, 0.0025688, -0.00037825, 2.5158e-05),
    9: (0.0, 0.0039612, -0.065909, 0.054308, -0.025495, 0.0054814, 0.0006786, -0.00067261, 0.00014339, -1.0608e-05),
    10: (0.0, -0.0046436, -0.031287, 0.023583, -0.01079, 0.0032197, -0.00057634, 4.8185e-05, 4.4632e-07, -2.4404e-07),
    11: (0.0, -0.007398, 0.0026245, -0.0017482, 0.00058758, -0.00015363, 2.81e-05, -3.3053e-06, 2.2529e-07, -6.5427e-09),
    12: (0.0, -0.045729, 0.017118, -0.005179, 0.0012917, -0.00026078, 3.7926e-05, -3.4701e-06, 1.7423e-07, -3.6334e-09),
    13: (-10.1935, 0.0063442, -0.0068031, 0.0018064, -0.00051248, 0.0001054, -1.3974e-05, 1.1397e-06, -5.1153e-08, 9.5468e-10),
    14: (0.0, 0.026261, -0.0088324, 0.0010994, -6.6372e-05, -1.1468e-06, 6.0524e-07, -5.0222e-08, 1.8484e-09, -2.6069e-11),
    15: (-2.2778, -0.0093812, 0.0013277, 4.4167e-05, -1.7709e-05, 1.4797e-06, -6.4505e-08, 1.617e-09, -2.2168e-11, 1.2909e-13),
    16: (0.0, -0.023709, 0.0042203, -0.00065135, 7.0225e-05, -4.9823e-06, 2.2395e-07, -6.1058e-09, 9.2193e-11, -5.9357e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.852, 0.9238, 1.55),  # 1
    (12.178, 0.1866, None),
    (5.6774, 0.25, 1.68),
    (3.685, 0.2681, None),
    (10.7362, 0.3397, 1.55),  # 5
    (16.9816, 0.2794, None),
    (-21.9602, 0.6596, 1.57),
    (-8.2042, 0.1119, None),
    (-17.1704, 0.3181, 1.68),
    (-224.3568, 0.586, None),  # 10
    (70.8174, 0.5, 1.57),
    (56.5754, 0.4323, None),
    (3.3549, 0.695, 1.55),
    (38.8507, 0.9767, None),
    (-3.6014, 0.5052, 1.54),  # 15
    (6.0924, 0.1576, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.6438, None),  # 18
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
