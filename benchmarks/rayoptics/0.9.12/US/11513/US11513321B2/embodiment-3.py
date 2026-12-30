"""Miniature camera lens, 8 elements, 7.946 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.4  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.1735, 0.0020977, -0.0053809, 0.0058915, -0.0046247, 0.0022968, -0.00073781, 0.0001466, -1.6282e-05, 7.6326e-07),
    2: (-0.57017, -0.0010513, -0.0078353, 0.011582, -0.011955, 0.0076407, -0.00303, 0.00072112, -9.3343e-05, 4.9855e-06),
    3: (9.7444, -0.0096605, -0.01186, 0.010174, -0.006639, 0.003012, -0.00086719, 0.0001437, -1.0553e-05, 1.1868e-08),
    4: (-14.285, 0.03266, -0.066877, 0.0657, -0.040708, 0.016732, -0.0045959, 0.00081949, -8.6074e-05, 4.0198e-06),
    5: (10.214, 0.032155, -0.066738, 0.063613, -0.035756, 0.012183, -0.0024603, 0.00025904, -7.8847e-06, -5.0541e-07),
    6: (-0.66192, -0.0072559, -0.00082487, 0.0019325, -0.0012267, 0.00048627, -0.00013273, 2.4528e-05, -2.7933e-06, 1.4232e-07),
    7: (38.043, -0.00096447, -0.0025939, 0.0034472, -0.0017054, 0.00045603, -5.8988e-05, 4.0749e-07, 7.2422e-07, -5.5494e-08),
    8: (7.8538, 0.001747, -0.00251, 0.0021986, -0.00084932, 0.00013382, 1.3405e-05, -8.9132e-06, 1.321e-06, -6.7667e-08),
    9: (149.48, 0.011783, -0.016777, 0.0055801, -1.8212e-05, -0.00073922, 0.00029783, -5.7862e-05, 5.7898e-06, -2.3713e-07),
    10: (98.509, 0.017199, -0.021441, 0.0078071, -0.001317, -8.3725e-05, 8.6515e-05, -1.7482e-05, 1.619e-06, -5.8174e-08),
    11: (-58.367, 0.010847, -0.004051, 0.00077463, -0.0001136, 1.7005e-05, -3.438e-06, 5.0323e-07, -3.8636e-08, 1.154e-09),
    12: (-34.746, -0.010589, 0.0052753, -0.0019281, 0.00048621, -8.2691e-05, 9.0327e-06, -6.0439e-07, 2.2453e-08, -3.5311e-10),
    13: (-15.169, -0.0031069, -5.0507e-07, -0.00014286, 2.3841e-05, -2.6613e-06, 2.0058e-07, -7.8739e-09, 9.5216e-11, 1.7214e-12),
    14: (1.0232, -0.0015692, -0.00016004, -4.3801e-05, 4.6867e-06, -7.7166e-08, -9.375e-09, 4.8982e-10, -9.0403e-12, 6.3321e-14),
    15: (-0.43989, -0.011494, 0.0013884, -9.7915e-05, 9.3557e-06, -7.585e-07, 3.672e-08, -1.0136e-09, 1.4793e-11, -9.075e-14),
    16: (-29.327, -0.0091803, 0.00030185, 1.2199e-05, -2.1452e-06, 1.2866e-07, -4.4609e-09, 9.2733e-11, -1.0478e-12, 4.4006e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.177, 0.396, 1.5444),  # 1
    (3.55, 0.455, None),
    (6.876, 0.261, 1.67),
    (6.732, 0.02, None),
    (7.194, 0.86, 1.5444),  # 5
    (-10.388, 0.546, None),
    (15.673, 0.301, 1.67),
    (8.457, 0.71, None),
    (43.438, 0.3, 1.6501),
    (25.064, 0.489, None),  # 10
    (6.619, 0.511, 1.67),
    (4.515, 0.483, None),
    (3.79, 0.846, 1.67),
    (12.599, 1.688, None),
    (-5.402, 0.7, 1.67),  # 15
    (9.736, 0.383, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.323, None),  # 18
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
