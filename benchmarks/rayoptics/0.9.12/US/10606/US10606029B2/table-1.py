"""Miniature camera lens, 6 elements, 4.122 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 1.87344

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.44744, 0.0030863, -0.013888, -0.019237, 0.0093463, 0.0023034, 0.010576, -0.022049),
    3: (-2.3147, -0.14443, 0.093713, -0.021871, -0.019982, 0.012521, -0.0018606, -0.016208),
    4: (12.302, -0.16915, 0.1771, -0.056734, -0.01811, 0.014167, 0.010395, -0.017432),
    5: (4.6534, -0.05411, 0.074981, -0.027772, 0.017784, -0.030352, 0.043617, -0.027198),
    6: (0.0, -0.057951, 0.0024435, -0.015846, -0.019345, 0.028662, -0.022936, 0.011983),
    7: (-0.34478, -0.06775, -0.026242, 0.0018552, 0.003242, -0.013559, 0.0087974, -0.0018882),
    8: (-44.727, -0.12234, 0.071539, -0.013878, -0.00013572, 0.0024919, -0.0012829, 0.00015615),
    9: (16.269, -0.12366, 0.060219, -0.00097713, -0.0021187, -0.00032703, 0.0001118, -8.9313e-08),
    10: (-2.8858, -0.059055, 0.002369, -0.00067706, -0.0011081, 0.00058046, -0.00018464, 2.4932e-05),
    11: (0.0, 0.039518, -0.032236, 0.0089722, -0.0015516, 0.00017853, -1.5658e-05, 9.1118e-07),
    12: (-1.6372, 0.022764, -0.015538, 0.0058393, -0.0009872, 8.9929e-05, -4.2344e-06, 6.9361e-08),
    13: (-165.92, 0.0064718, -0.0082377, 0.0026601, -0.00051104, 5.2722e-05, -2.6676e-06, 5.727e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.838, 0.2, 1.5439),  # 1
    (0.0, 0.23, 1.5439),  # 2: stop
    (5.609, 0.088, None),
    (5.733, 0.404, 1.6448),
    (3.051, 0.307, None),  # 5
    (8.773, 0.604, 1.5439),
    (-5.345, 0.267, None),
    (-4.301, 0.362, 1.7174),
    (-15.103, 0.257, None),
    (3.061, 0.56, 1.713),  # 10
    (-46.883, 0.853, None),
    (-1.337, 0.231, 1.5352),
    (-15.741, 0.35, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.183, None),  # 15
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
lens = build(ROWS, angle=43.1)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
