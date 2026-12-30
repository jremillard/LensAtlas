"""Miniature camera lens, 6 elements, 4.128 mm, f/2. RayOptics 0.9.12.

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
EPD = 2.064

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.48658, -0.014447292, 0.007145825, -0.011990539, 0.013469999, -0.009490211, 0.003123078, -0.000791),
    3: (-0.60372, -0.053119444, 0.008678773, 0.008996368, -0.004965237, -0.016145121, 0.007612232, -0.000473788),
    4: (-5.6141, -0.006618662, -0.03877324, 0.009790082, 0.036129819, -0.074372826, 0.032120206, -0.003392346),
    5: (11.18, -0.05096643, -0.039626489, -0.041823658, 0.055968899, -0.069686301, 0.027922376, -6.85139e-05),
    6: (-48219000000000.0, -0.079986531, -0.036793335, -0.06890408, -0.010297061, 0.028223107, 0.004478198, -0.001609119),
    7: (-101820000.0, -0.039346568, 0.035106904, -0.13791871, 0.15363703, -0.087299231, 0.020436979, -0.000288536),
    8: (2.8026, -0.02337796, 0.056419161, 0.075651813, -0.056584536, -0.011854447, 0.0206, -0.00476),
    9: (-0.29235, -0.00053109, -0.033259579, 0.062882006, -0.036616969, 0.018325722, -0.00281, -6.67e-05),
    10: (-15.757, 0.053745183, -0.21610571, 0.35739058, -0.42974817, 0.303, -0.112, 0.0165),
    11: (12.063, -0.15836941, 0.22916942, -0.25792734, 0.172, -0.0636, 0.0124, -0.000994),
    12: (-12.447, -0.15836941, 0.031721395, -0.002320618, -0.000273591, 1.50452e-05, 7.75e-06, -7.4e-07),
    13: (-5.5223, -0.11032325, 0.016205005, -0.002997315, 0.000322, -1.76e-05, 3.74e-07, -2.14e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.896, 0.276, 1.535),  # 1
    (0.0, 0.141, 1.535),  # 2: stop
    (2.366, 0.098, None),
    (2.268, 0.489, 1.514),
    (5.109, 0.272, None),  # 5
    (-1071.594, 0.219, 1.705584),
    (-148.915, 0.294, None),
    (-2.733, 0.539, 1.53),
    (-1.545, 0.049, None),
    (-2.97, 0.25, 1.614),  # 10
    (-26.006, 0.243, None),
    (2.102, 1.096, 1.708107),
    (1.876, 0.648, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.623, None),  # 15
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
lens = build(ROWS, angle=40.39)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
