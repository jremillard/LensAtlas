"""Miniature camera lens, 6 elements, 4.055 mm, f/2. RayOptics 0.9.12.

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
EPD = 2.0275

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.45963, -0.016074927, 0.004945549, -0.010875544, 0.013310939, -0.010466726, 0.002451649, -0.000662),
    3: (-0.37983, -0.049577103, 0.005774298, 0.007486289, -0.006305638, -0.016972257, 0.006959908, -0.001460599),
    4: (-4.9505, 0.002323515, -0.035958521, 0.007855192, 0.03518964, -0.075518138, 0.030605888, -0.004623072),
    5: (11.065, -0.038526542, -0.037970721, -0.0438481, 0.055787071, -0.069231215, 0.027972544, -0.000563),
    6: (-14189000.0, -0.072109362, -0.025750928, -0.064257784, -0.009609297, 0.02779729, 0.004079943, -0.001739984),
    7: (-4551400.0, -0.048533915, 0.027809225, -0.13968715, 0.15418043, -0.086534123, 0.020893147, -0.000110826),
    8: (2.867, -0.040961239, 0.060917299, 0.079219557, -0.055872389, -0.012165396, 0.020295695, -0.00483),
    9: (-0.34626, -0.001293472, -0.027208798, 0.065295076, -0.035991333, 0.018417469, -0.002844988, -4.93e-05),
    10: (-15.999, 0.061287263, -0.21066279, 0.35941664, -0.43115533, 0.30182784, -0.112, 0.016729399),
    11: (-14.528, -0.14708138, 0.23147969, -0.25824423, 0.17146599, -0.063671071, 0.012373569, -0.00099),
    12: (-16.988, -0.14708138, 0.031587749, -0.002289016, -0.000271302, 1.49381e-05, 7.71611e-06, -7.4e-07),
    13: (-10.643, -0.11166705, 0.016101909, -0.002977514, 0.000324, -1.77e-05, 3.63e-07, -3.14e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.848, 0.269, 1.535),  # 1
    (0.0, 0.12, 1.535),  # 2: stop
    (2.329, 0.086, None),
    (2.252, 0.449, 1.514),
    (4.94, 0.278, None),  # 5
    (-113.728, 0.187, 2.085837),
    (-90.25, 0.34, None),
    (-2.764, 0.522, 1.53),
    (-1.463, 0.05, None),
    (-2.465, 0.249, 1.614),  # 10
    (-8.986, 0.268, None),
    (2.408, 0.956, 2.080749),
    (1.962374, 0.699, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.675, None),  # 15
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
lens = build(ROWS, angle=40.895)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
