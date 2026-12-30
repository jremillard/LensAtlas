"""Wide-angle lens, 6 elements, 2.466 mm, f/2.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.09115

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    2: (12.4203, 0.049853, -0.031839, 0.0099544, -0.0018999, 0.00023537, -1.9053e-05, 9.7373e-07, -2.8523e-08, 3.649e-10, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.377251, 0.08438, -0.015425, -0.086952, 0.10499, -0.071357, 0.032277, -0.0091674, 0.0014306, -9.2369e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-29.7229, 0.06622, -0.010794, -0.047806, 0.089074, -0.088325, 0.058248, -0.025646, 0.0070099, -0.0010577, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (7.66465, 0.066218, 0.011797, -0.074114, 0.14339, -0.14899, 0.10177, -0.046741, 0.012649, -0.001461, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-31.381, 0.014269, -0.0034707, 0.00011969, 0.0010316, -0.00084751, 0.00034573, -7.9461e-05, 9.8233e-06, -5.1126e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-3.25037, -0.10104, 0.048261, 0.0044816, -0.020685, 0.012146, -0.0035902, 0.00059962, -5.4509e-05, 2.1324e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-3.25037, -0.10104, 0.048261, 0.0044816, -0.020685, 0.012146, -0.0035902, 0.00059962, -5.4509e-05, 2.1324e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-80.9912, -0.057687, 0.034163, -0.013455, 0.0038863, -0.00086115, 0.00014594, -1.7226e-05, 1.2135e-06, -3.7659e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-8.23885, 0.049508, -0.066536, 0.042162, -0.017554, 0.0047179, -0.00072317, 2.3412e-05, 1.3512e-05, -2.6861e-06, 1.9333e-07, 1.7877e-09, -1.2226e-09, 7.6317e-11, -1.6104e-12),
    14: (-5.13229, 0.0014933, -0.004779, -0.0049286, 0.0083462, -0.0056241, 0.0023082, -0.00064172, 0.00012579, -1.7614e-05, 1.7537e-06, -1.2135e-07, 5.5478e-09, -1.5068e-10, 1.8404e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -3.196, None),  # 1
    (14.829, 0.642, 1.5362),
    (1.783, 0.82, None),
    (14.415, 0.395, 1.6613),
    (8.903, 1.339, None),  # 5
    (0.0, 0.102, None),  # 6: stop
    (194.524, 1.662, 1.7292),
    (-2.889, 0.933, None),
    (6.527, 2.2, 1.5362),
    (-2.653, 0.005, None),  # 10
    (-2.653, 1.002, 1.6613),
    (10.535, 0.778, None),
    (1.959, 0.926, 1.5362),
    (5.123, 0.486, None),
    (0.0, 0.3, 1.5168),  # 15
    (0.0, 0.05, None),
    (0.0, 0.4, 1.5168),
    (0.0, 0.585, None),  # 18
]


def build(table, epd=EPD, angle=0.0, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[6]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
lens = build(ROWS, angle=72.8)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
