"""Wide-angle lens, 6 elements, 3.51 mm, f/1.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 2.01724

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (93.128, 0.10005, -0.047676, 0.056032, -0.053284, 0.034497, -0.014233, 0.003591, -0.00051146, 3.1023e-05),
    3: (-34.281, 0.10667, 0.056082, -0.2447, 0.51399, -0.64813, 0.51384, -0.24852, 0.067167, -0.0078121),
    5: (-1.512, 0.065424, -0.2455, 1.0575, -2.7183, 4.4251, -4.5703, 2.8925, -1.0183, 0.15119),
    6: (-98.951, 0.0034465, -0.18553, 1.0296, -3.2507, 6.2038, -7.305, 5.1807, -2.0266, 0.33454),
    7: (49.915, -0.021281, 0.15651, -0.93109, 2.3396, -3.1738, 2.0883, -0.20881, -0.4969, 0.19584),
    8: (3.693, 0.068675, -0.4931, 0.39661, 0.068028, 0.22629, -1.2085, 1.3908, -0.6785, 0.12535),
    9: (28.985, -0.12781, 0.33895, -2.6593, 6.6779, -8.6949, 6.4781, -2.7504, 0.61488, -0.055994),
    10: (-93.959, -0.10109, 0.27689, -0.90668, 1.4258, -1.3174, 0.76081, -0.26796, 0.052361, -0.0043344),
    11: (39.636, -0.094292, 0.26146, -0.52962, 0.46998, -0.18904, 0.024449, 0.0059724, -0.002266, 0.00020604),
    12: (-3.4433, -0.066012, -0.027055, 0.087652, -0.097677, 0.059827, -0.020324, 0.0038442, -0.00038108, 1.5476e-05),
    13: (-40.61, -0.027624, -0.045355, 0.041646, -0.017726, 0.0044041, -0.00066158, 5.899e-05, -2.8708e-06, 5.8632e-08),
    14: (-4.9299, -0.047451, 0.013148, -0.0021748, 0.00011847, 2.1551e-05, -4.9383e-06, 4.3336e-07, -1.8395e-08, 3.0611e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.103, None),  # 1
    (-19.685, 0.247, 1.5444),
    (733.848, 0.856, None),
    (0.0, -0.182, None),  # 4: stop
    (2.531, 0.543, 1.5444),  # 5
    (3406.508, 0.487, None),
    (-8.578, 0.507, 1.5444),
    (-3.423, 0.034, None),
    (-8.66, 0.406, 1.661),
    (6.561, 0.132, None),  # 10
    (-13.458, 1.351, 1.5444),
    (-0.814, 0.098, None),
    (23.766, 0.554, 1.5385),
    (0.816, 0.76, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.536, None),  # 16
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
lens = build(ROWS, angle=48.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
