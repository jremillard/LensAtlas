"""Miniature camera lens, 6 elements, 6 mm, f/1.31. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    2: (-0.1245, 0.0045486, -0.018741, 0.058852, -0.11239, 0.13841, -0.11582, 0.067978, -0.028471, 0.0085504, -0.0018267, 0.00027089, -2.6498e-05, 1.537e-06, -4.0034e-08),
    3: (-0.2941, -0.13421, 0.3093, -0.627, 0.9029, -0.92285, 0.6803, -0.36637, 0.14503, -0.042105, 0.0088507, -0.00131, 0.00012939, -7.6524e-06, 2.0489e-07),
    4: (-0.9822, -0.11918, 0.2983, -0.5947, 0.8251, -0.79516, 0.5358, -0.25177, 0.080662, -0.016413, 0.0016211, 8.9989e-05, -4.7905e-05, 5.5475e-06, -2.3242e-07),
    5: (-75.9059, 0.011562, 0.18071, -0.91519, 2.6223, -4.9174, 6.1932, -5.3719, 3.2747, -1.4166, 0.43316, -0.091637, 0.012771, -0.0010554, 3.9195e-05),
    6: (-5.7494, 0.012797, 0.35854, -1.3172, 3.2015, -5.438, 6.4136, -5.2773, 3.0482, -1.2336, 0.344, -0.063488, 0.0071269, -0.00040087, 5.7332e-06),
    7: (0.5807, -0.11032, 0.50763, -1.4307, 3.3945, -6.3693, 9.1289, -9.9782, 8.3904, -5.4547, 2.7121, -0.99475, 0.25107, -0.038382, 0.0026356),
    8: (-0.0292, -0.16551, -0.1369, 2.0712, -10.93, 36.136, -82.043, 132.5, -154.58, 130.57, -79.046, 33.413, -9.3582, 1.5595, -0.117),
    9: (0.785, -0.072333, 0.020327, -0.38865, 3.1727, -14.165, 40.328, -77.792, 104.69, -99.333, 66.095, -30.135, 8.9481, -1.555, 0.1196),
    10: (-99.0, -0.035644, -0.066791, 0.6221, -2.4268, 5.7129, -9.031, 10.013, -7.94, 4.5251, -1.8377, 0.51865, -0.096622, 0.010677, -0.00052974),
    11: (99.0, -0.21074, 0.46303, -1.0384, 1.9305, -2.8623, 3.2902, -2.8825, 1.899, -0.92713, 0.32866, -0.081901, 0.013564, -0.0013377, 5.9368e-05),
    12: (-14.1928, -0.20621, -0.13115, 0.84246, -1.864, 2.6429, -2.6077, 1.8421, -0.94255, 0.34963, -0.093009, 0.017282, -0.0021283, 0.00015602, -5.1511e-06),
    13: (-1.0, -0.4, 0.30917, -0.13055, -0.13097, 0.32822, -0.3465, 0.23269, -0.10806, 0.035588, -0.0083126, 0.0013487, -0.00014468, 9.2351e-06, -2.6571e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.13, None),  # 1
    (2.6911, 0.9462, 1.55),
    (2.8988, 0.02, None),
    (1.8097, 1.1849, 1.55),
    (13.0047, 0.0698, None),  # 5
    (-9.2467, 0.24, 1.67),
    (3.1685, 0.2366, None),
    (1.8123, 0.2519, 1.67),
    (2.3258, 1.1633, None),
    (-128.2001, 0.5295, 1.67),  # 10
    (492.2046, 0.3011, None),
    (1.7626, 0.3, 1.55),
    (1.535, 0.2501, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.6966, None),  # 15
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
