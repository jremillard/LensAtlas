"""Miniature camera lens, 7 elements, 9.02 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.44  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-4.6717, 0.020357, -0.0026048, 0.00053077, -1.0579e-05, -4.6436e-05, 2.0658e-05, -4.6593e-06, 5.6047e-07, -2.9912e-08),
    2: (15.0776, -0.001799, 0.00075636, -0.00093427, 0.00078041, -0.00041515, 0.00013606, -2.6812e-05, 2.9031e-06, -1.3362e-07),
    3: (74.3459, 0.00035857, 0.0013464, -0.00041906, 0.00035024, -0.0002187, 8.9509e-05, -2.1468e-05, 2.774e-06, -1.4807e-07),
    4: (5.8926, 0.0014412, 0.0016823, 4.9272e-05, -0.00042965, 0.00056469, -0.00034383, 0.00011893, -2.1848e-05, 1.689e-06),
    5: (57.5877, -0.0079493, -0.00066889, 0.00056504, -0.00052371, 0.00032039, -0.00012337, 2.7825e-05, -3.2039e-06, 1.118e-07),
    6: (98.8836, -0.0076398, 0.0012696, -0.0022116, 0.0018498, -0.0010108, 0.00035747, -8.1287e-05, 1.0788e-05, -6.6317e-07),
    7: (-98.9862, -0.019413, 0.0020502, -0.0017612, 0.00044043, 1.6999e-05, -4.1087e-05, 7.5852e-06, 2.8079e-08, -8.1983e-08),
    8: (99.0, -0.0228, 0.0072941, -0.0060358, 0.003518, -0.0014909, 0.00043402, -8.0619e-05, 8.5662e-06, -3.9017e-07),
    9: (24.9523, -0.020615, 0.0069156, -0.0023449, 0.00054774, -9.6678e-05, 1.2443e-05, -1.0351e-06, 4.878e-08, -1.0113e-09),
    10: (-67.414, -0.021319, 0.0057649, -0.0012226, 0.00018209, -1.9789e-05, 1.6068e-06, -8.9657e-08, 2.9382e-09, -4.2766e-11),
    11: (-3.0062, -0.010774, 0.00028767, 0.00013604, -4.0469e-05, 5.8355e-06, -6.3103e-07, 4.582e-08, -1.7789e-09, 2.7317e-11),
    12: (99.0, -0.0012611, -0.0011151, 0.00027227, -2.4853e-05, -8.5833e-08, 1.6593e-07, -1.1588e-08, 3.3368e-10, -3.5972e-12),
    13: (-5.2134, -0.022696, 0.0038908, -0.00033319, 1.778e-05, -6.2198e-07, 1.4277e-08, -2.0687e-10, 1.7099e-12, -6.1109e-15),
    14: (-99.0, -0.012365, 0.001677, -0.0001217, 4.4621e-06, -4.2393e-08, -2.8801e-09, 1.187e-10, -1.8122e-12, 1.0244e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.0799, 1.1383, 1.55),  # 1
    (13.212, 0.25, None),
    (23.5886, 0.4449, 1.67),
    (7.7387, 0.3983, None),
    (15.1435, 0.4, 1.55),  # 5
    (20.5736, 0.4343, None),
    (-74.4294, 0.4175, 1.67),
    (38.7375, 0.4904, None),
    (16.4808, 0.7409, 1.65),
    (18.2153, 0.8965, None),  # 10
    (5.9356, 0.9245, 1.55),
    (-278.5706, 1.7312, None),
    (-4.4562, 0.6711, 1.54),
    (11.3201, 0.5313, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.3185, None),  # 16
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
