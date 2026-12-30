"""Wide-angle lens, 6 elements, 2.464 mm, f/2.26. RayOptics 0.9.12.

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
EPD = 1.09027

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    2: (12.1333, 0.049759, -0.031845, 0.0099541, -0.0018999, 0.00023537, -1.9053e-05, 9.7375e-07, -2.8522e-08, 3.6453e-10, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.376593, 0.081357, -0.015459, -0.086965, 0.10499, -0.071355, 0.032278, -0.0091672, 0.0014307, -9.2348e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-28.1947, 0.066224, -0.010799, -0.04781, 0.089073, -0.088326, 0.058248, -0.025647, 0.0070099, -0.0010577, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (9.3401, 0.068977, 0.01166, -0.073819, 0.14338, -0.149, 0.10177, -0.046746, 0.012645, -0.0014635, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-30.1905, 0.014328, -0.003469, 0.00011929, 0.0010314, -0.00084752, 0.00034575, -7.9456e-05, 9.8251e-06, -5.1089e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-3.21246, -0.10015, 0.048083, 0.004446, -0.020687, 0.012145, -0.00359, 0.00059962, -5.4505e-05, 2.1345e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-3.21246, -0.10015, 0.048083, 0.004446, -0.020687, 0.012145, -0.00359, 0.00059962, -5.4505e-05, 2.1345e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-104.341, -0.057865, 0.034166, -0.013455, 0.0038865, -0.00086113, 0.00014594, -1.7226e-05, 1.2135e-06, -3.767e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-8.29736, 0.049386, -0.0665, 0.042161, -0.017554, 0.0047179, -0.00072317, 2.3412e-05, 1.3512e-05, -2.6861e-06, 1.9333e-07, 1.7877e-09, -1.2226e-09, 7.6317e-11, -1.6104e-12),
    14: (-5.7097, 0.0014574, -0.0047684, -0.0049288, 0.0083461, -0.0056241, 0.0023082, -0.00064172, 0.00012579, -1.7614e-05, 1.7537e-06, -1.2135e-07, 5.5478e-09, -1.5068e-10, 1.8404e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -3.099, None),  # 1
    (15.158, 0.584, 1.5362),
    (1.785, 0.807, None),
    (15.943, 0.383, 1.6613),
    (8.357, 1.325, None),  # 5
    (0.0, 0.081, None),  # 6: stop
    (200.473, 1.609, 1.7292),
    (-2.898, 0.857, None),
    (6.62, 2.145, 1.5362),
    (-2.7, 0.005, None),  # 10
    (-2.7, 0.895, 1.6613),
    (10.731, 0.753, None),
    (1.971, 0.876, 1.5362),
    (5.271, 0.546, None),
    (0.0, 0.3, 1.5168),  # 15
    (0.0, 0.088, None),
    (0.0, 0.4, 1.5168),
    (0.0, 0.773, None),  # 18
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
lens = build(ROWS, angle=76.715)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
