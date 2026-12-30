"""Projection lens with an image inside, 22 elements, 1 mm, f/2.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 34
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-4.62865906, -0.00131434131, 0.00313029606, -0.00086008484, 0.000114981254, 3.01391764e-06, -2.96308278e-06, 1.91694185e-07, 3.48603403e-08, -4.49381221e-09, -1.14009677e-10, 3.74325909e-11, -7.69902407e-13, -1.09734529e-13, 4.68160462e-15),
    2: (-15.4702801, 0.0139603127, -0.0212309352, 0.0216852752, -0.0154446658, 0.00769599637, -0.00272191549, 0.000697174741, -0.00013093501, 1.80491937e-05, -1.80490076e-06, 1.27322449e-07, -6.00276672e-09, 1.69638103e-10, -2.17213913e-12),
    22: (-4.70989034, -0.019534129, 0.0218564697, -0.00309485795, -0.00923843964, 0.00786708986, -0.0028404298, 0.000423047287, 2.19287055e-05, -1.21477084e-05, -1.02013594e-06, 7.83083287e-07, -1.19550733e-07, 8.26620344e-09, -2.51445531e-10),
    23: (-3.30676889, -0.0211971082, 0.0277007396, -0.0120307077, 0.00226736247, 6.46348628e-05, 2.31858087e-05, -5.63516243e-05, 9.14837295e-06, 1.62258593e-06, -2.73924227e-07, -6.59117382e-08, 5.10996258e-09, 2.37086884e-09, -2.59368226e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-21.4405, 0.782, 1.491),  # 1
    (17.7064, 1.3307, None),
    (12.3995, 0.512, 1.6968),
    (5.8474, 1.8914, None),
    (17.8585, 0.3736, 1.90366),  # 5
    (4.2588, 2.7441, None),
    (-9.7681, 0.2771, 1.62041),
    (8.5571, 2.6113, None),
    (-33.3349, 0.2961, 1.72047),
    (7.196, 1.6544, 1.7725),  # 10
    (-18.4217, 3.4806, None),
    (464.2384, 1.1394, 1.60342),
    (-10.4453, 0.1622, None),
    (14.1446, 0.7349, 1.65412),
    (75.8432, 9.185, None),  # 15
    (21.1025, 1.1432, 1.497),
    (-19.9429, 0.0585, None),
    (20.3186, 1.9942, 1.58913),
    (-7.2687, 0.3242, 1.84666),
    (6.2264, 3.0602, 1.497),  # 20
    (-9.1914, 3.8812, None),
    (-4.8098, 0.782, 1.53158),
    (-3.9102, 0.0586, None),
    (26.1899, 1.0628, 1.80518),
    (-42.581, 9.5914, None),  # 25
    (-39.1017, 1.4214, 1.80518),
    (-12.5575, 20.8672, None),
    (74.8075, 0.3183, 1.8061),
    (14.4744, 0.8662, None),
    (-20.4166, 0.6343, 1.834),  # 30
    (-10.9626, 0.5978, None),
    (8.8399, 1.4285, 1.59282),
    (-52.3864, 5.6031, None),
    (0.0, 3.513, None),
    (-5.3098, 0.216, 1.76182),  # 35
    (6.3867, 1.2171, 1.497),
    (-7.0387, 0.0057, None),
    (24.3776, 0.7938, 1.497),
    (-11.2764, 2.8425, None),
    (356.1866, 1.0854, 1.89286),  # 40
    (-9.0726, 3.5191, None),
    (0.0, 4.8877, 1.51633),
    (0.0, 0.0037, None),  # 43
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
