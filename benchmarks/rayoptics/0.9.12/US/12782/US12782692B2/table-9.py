"""Wide-angle lens, 6 elements, 2.661 mm, f/2.26. RayOptics 0.9.12.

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
EPD = 1.17743

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    2: (10.6617, 0.049304, -0.031854, 0.0099537, -0.0018999, 0.00023537, -1.9053e-05, 9.7373e-07, -2.8547e-08, 3.6476e-10, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.393023, 0.08643, -0.016031, -0.087061, 0.10497, -0.071357, 0.032278, -0.0091671, 0.0014306, -9.2359e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-24.3138, 0.066436, -0.01063, -0.047817, 0.089066, -0.088324, 0.058249, -0.025647, 0.0070099, -0.0010576, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-5.42111, 0.06245, 0.010201, -0.074164, 0.14348, -0.14891, 0.10184, -0.046738, 0.01265, -0.0014651, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-36.0384, 0.014205, -0.0035111, 0.00012484, 0.0010325, -0.00084726, 0.00034578, -7.9454e-05, 9.8228e-06, -5.1162e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-6.11917, -0.10007, 0.048169, 0.0044387, -0.020688, 0.012145, -0.0035905, 0.00059957, -5.4513e-05, 2.1319e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-6.11917, -0.10007, 0.048169, 0.0044387, -0.020688, 0.012145, -0.0035905, 0.00059957, -5.4513e-05, 2.1319e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-36.0522, -0.057242, 0.034168, -0.013455, 0.0038863, -0.00086115, 0.00014594, -1.7227e-05, 1.2135e-06, -3.7674e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-8.61973, 0.049034, -0.066523, 0.042163, -0.017554, 0.0047178, -0.00072317, 2.3411e-05, 1.3512e-05, -2.6861e-06, 1.9333e-07, 1.7877e-09, -1.2226e-09, 7.6317e-11, -1.6104e-12),
    14: (-4.57527, 0.0010625, -0.0048594, -0.004931, 0.0083461, -0.0056241, 0.0023082, -0.00064172, 0.00012579, -1.7614e-05, 1.7537e-06, -1.2135e-07, 5.5478e-09, -1.5068e-10, 1.8404e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -3.116, None),  # 1
    (15.32, 0.645, 1.5362),
    (1.747, 0.807, None),
    (8.723, 0.343, 1.6613),
    (8.352, 1.321, None),  # 5
    (0.0, 0.062, None),  # 6: stop
    (160.603, 1.593, 1.7241),
    (-2.925, 0.909, None),
    (6.898, 2.212, 1.5362),
    (-2.717, 0.005, None),  # 10
    (-2.717, 1.103, 1.6613),
    (11.565, 0.784, None),
    (2.011, 0.871, 1.5362),
    (4.934, 0.498, None),
    (0.0, 0.3, 1.5168),  # 15
    (0.0, 0.054, None),
    (0.0, 0.4, 1.5168),
    (0.0, 0.644, None),  # 18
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
lens = build(ROWS, angle=73.605)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
