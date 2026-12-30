"""Miniature camera lens, 7 elements, 3.864 mm, f/2. RayOptics 0.9.12.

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
EPD = 1.94239

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.39988, -0.0020565, 0.026418, -0.087014, 0.17214, -0.1814, 0.095837, -0.019267),
    3: (9.4692, -0.16004, 0.12335, -0.020074, -0.16418, 0.19841, -0.11344, 0.025645),
    4: (12.582, -0.26738, 0.24396, -0.027045, -0.32363, 0.33299, -0.11092, -0.0016743),
    5: (6.7839, -0.1769, 0.13716, -0.019475, -0.057138, -0.36375, 0.6306, -0.30455),
    6: (45.471, -0.087804, -0.013428, 0.32059, -1.418, 2.4807, -2.1398, 0.72685),
    7: (0.0, -0.047928, -0.028224, -0.0010559, -0.0030062, -0.0034008, 8.9042e-05, 0.004466),
    8: (0.0, -0.0036835, -0.004946, 0.00065434, 0.0014014, -0.00046108, 0.003993, 0.00015009),
    9: (-78.872, -0.092122, 0.11684, -0.14155, 0.0077765, 0.16025, -0.15037, 0.04514),
    10: (7.1191, -0.30678, 0.24496, -0.34384, 0.31828, -0.28474, 0.16868, -0.047983),
    11: (-86.961, -0.21312, 0.03129, 0.18925, -0.32682, 0.25562, -0.10061, 0.014738),
    12: (24.556, -0.009004, -0.096059, 0.14641, -0.1438, 0.071047, -0.017786, 0.0015891),
    13: (-97.274, 0.044015, -0.0043823, -0.046309, 0.029871, -0.0080173, 0.0010374, -5.3308e-05),
    14: (5.6558, -0.25423, 0.18901, -0.082801, 0.024135, -0.0042524, 0.0003933, -1.3975e-05),
    15: (-15.074, -0.15715, 0.097324, -0.045903, 0.012887, -0.0021025, 0.00018216, -6.5012e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.758, 0.252, 1.5435),  # 1
    (0.0, 0.334, 1.5435),  # 2: stop
    (3.619, 0.065, None),
    (4.026, 0.196, 1.6614),
    (2.806, 0.193, None),  # 5
    (6.915, 0.519, 1.5435),
    (-8.606, 0.081, None),
    (-14.058, 0.334, 2.1624),
    (-6.231, 0.359, None),
    (3.457, 0.171, 1.6355),  # 10
    (4.5, 0.274, None),
    (-6.928, 0.17, 1.9809),
    (-6.406, 0.369, None),
    (-8.107176836, 0.388, 1.5348),
    (2.037370028, 0.3, None),  # 15
    (0.0, 0.21, 1.5168),
    (0.0, 0.435, None),  # 17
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
lens = build(ROWS, angle=40.165)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
