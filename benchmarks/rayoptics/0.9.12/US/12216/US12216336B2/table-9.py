"""Wide-angle lens, 9 elements, 3.19 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.030282, -0.0070152, 0.0015919, -0.0002467, 2.4421e-05, -1.3436e-06, 3.069e-08),
    2: (0.0, 0.0061453, -0.0027928, 0.00094759, -0.00022371, 2.7843e-05, -1.7113e-06, 4.1439e-08),
    3: (0.0, -0.044125, 0.013911, -0.0091851, 0.010003, -0.0071922, 0.0020971, -0.00021742),
    4: (0.0, 0.0062479, 0.08533, -0.17295, 0.32295, -0.31671, 0.16695, -0.036134),
    5: (0.0, 0.015712, 0.023399, -0.047309, 0.093297, -0.1023, 0.059937, -0.015884),
    6: (0.0, 0.015928, -0.019868, 0.092771, -0.1723, 0.18034, -0.0949, 0.018848),
    8: (0.0, -0.0014133, -0.0022186, -0.0076876, 0.014829, -0.017069, 0.0094151, -0.0018412),
    9: (0.0, -0.045659, -0.01623, 0.026473, -0.038088, 0.03045, -0.013298, 0.0024894),
    10: (0.0, -0.040166, -0.057155, 0.026923, 0.0060453, -0.012588, 0.0058667, -0.00091805),
    11: (0.0, -0.042866, -0.033404, 0.028917, -0.0090618, 0.00062613, 0.00038329, -7.4967e-05),
    12: (0.0, -0.10217, 0.079493, -0.039839, 0.012669, -0.0024873, 0.00027775, -1.3641e-05),
    13: (0.0, -0.18915, 0.088849, -0.026572, 0.0032047, 0.00053707, -0.00019613, 1.5757e-05),
    14: (-1.4028, -0.070472, 0.0081007, 0.0022464, -0.001977, 0.00054299, -6.6446e-05, 3.0634e-06),
    15: (0.0, 0.043457, -0.034664, 0.012091, -0.00196, 0.00010732, 5.9216e-06, -6.5874e-07),
    16: (-0.7089, -0.15418, 0.0089191, 0.0096417, -0.0029885, 0.00037906, -2.2673e-05, 5.299e-07),
    17: (-0.9941, -0.18054, 0.0543, -0.0093027, 0.00093998, -5.5376e-05, 1.7778e-06, -2.4405e-08),
    18: (-1.1048, -0.052641, 0.029449, -0.0064719, 0.00074577, -4.6731e-05, 1.4962e-06, -1.8995e-08),
    19: (0.0, -0.037016, 0.0092209, -0.0013378, 0.00011301, -5.6327e-06, 1.5542e-07, -1.8472e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-139.2218, 0.7288, 1.57),  # 1
    (4.7228, 0.4282, None),
    (1.961, 0.3191, 1.67),
    (1.8398, 0.7227, None),
    (7.0969, 0.3438, 1.54),  # 5
    (118.9809, 0.087, None),
    (0.0, 0.1803, None),
    (14.6661, 0.7023, 1.54),
    (-3.4325, 0.4838, None),
    (-33.3333, 0.2645, 1.67),  # 10
    (24.7303, 0.0644, None),
    (6.0521, 0.5407, 1.54),
    (3.8831, 0.236, None),
    (2.1442, 0.9116, 1.54),
    (-5.0104, 0.4564, None),  # 15
    (2.6482, 0.25, 1.67),
    (2.3302, 0.4119, None),
    (-3.6037, 0.25, 1.67),
    (6.4485, 0.1685, None),
    (0.0, 0.21, 1.52),  # 20
    (0.0, 0.54, None),  # 21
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
