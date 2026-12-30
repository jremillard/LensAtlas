"""Miniature camera lens, 8 elements, 9 mm, f/1.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 4.7473

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.19143, -0.0010795, 0.0013997, -0.00040177, 4.993e-05, -2.1986e-07, -4.1722e-07, 0.0, 0.0, 0.0),
    3: (2.8441, -0.1608, 0.20159, -0.14974, 0.072898, -0.024035, 0.005333, -0.00076186, 6.3087e-05, -2.2947e-06),
    4: (-9.9618, -0.16968, 0.2282, -0.16825, 0.079316, -0.025079, 0.0054009, -0.00076733, 6.4892e-05, -2.4626e-06),
    5: (-8.592, -0.075305, 0.11453, -0.093074, 0.048856, -0.017911, 0.0048356, -0.00091377, 0.00010408, -5.215e-06),
    6: (9.6627, 0.020607, -0.012276, 0.010943, -0.0091867, 0.005052, -0.001561, 0.0002639, -2.249e-05, 7.2041e-07),
    7: (-18.584, 0.11118, -0.17266, 0.1562, -0.090942, 0.035623, -0.009277, 0.0015228, -0.0001418, 5.7e-06),
    8: (-5.3912, 0.079976, -0.1966, 0.19072, -0.11164, 0.04364, -0.011521, 0.0019668, -0.00019541, 8.5934e-06),
    9: (-4.5084, 0.0076887, -0.065244, 0.062905, -0.030213, 0.0082987, -0.0012618, 8.3569e-05, 0.0, 0.0),
    10: (-20.0, -0.0045278, -0.020255, 0.0097505, -0.0025497, 0.00021688, 0.0, 0.0, 0.0, 0.0),
    11: (-10.0, -0.00081512, -0.017756, 0.0081584, -0.0024679, 0.00051012, -7.738e-05, 7.5246e-06, 0.0, 0.0),
    12: (-1.1384, 0.02245, -0.024573, 0.010679, -0.0024826, -0.00099258, 0.00078808, -0.00018527, 1.5288e-05, 0.0),
    13: (-4.8225, -0.014695, 0.010741, -0.015145, 0.011883, -0.0057897, 0.0016116, -0.00023428, 1.3814e-05, 0.0),
    14: (-10.0, -0.094984, 0.041052, -0.026199, 0.014938, -0.0058625, 0.0013933, -0.00017909, 9.5129e-06, 0.0),
    15: (-7.9771, -0.06377, 0.020201, -0.0069693, 0.0020544, -0.00039313, 4.4232e-05, -2.6662e-06, 6.6143e-08, 0.0),
    16: (9.2854, -0.035646, 0.013317, -0.0048081, 0.0011406, -0.00013944, 6.0008e-06, 3.4812e-07, -4.3972e-08, 1.228e-09),
    17: (-2.1239, -0.040155, 0.013455, -0.0043827, 0.0010269, -0.00016306, 1.7392e-05, -1.202e-06, 4.8167e-08, -8.3527e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.095, 1.039, 1.5444),  # 1
    (0.0, 0.137, 1.5444),  # 2: stop
    (5.108, 0.106, None),
    (2.548, 0.3, 1.68),
    (2.645, 0.318, None),  # 5
    (9.04, 1.098, 1.5444),
    (-18.661, 0.109, None),
    (8.138, 0.32, 1.68),
    (4.391, 0.694, None),
    (42.829, 0.398, 1.68),  # 10
    (24.048, 0.634, None),
    (-4.86, 0.5, 1.68),
    (-3.967, 0.05, None),
    (13.649, 0.5, 1.5444),
    (5.779, 1.149, None),  # 15
    (-15.085, 0.513, 1.5444),
    (17.234, 0.4, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.665, None),  # 19
]


def build(table, epd=EPD, angle=0.0, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle or 1.0, flds=[0.0, angle or 1.0])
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


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=23.65)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
