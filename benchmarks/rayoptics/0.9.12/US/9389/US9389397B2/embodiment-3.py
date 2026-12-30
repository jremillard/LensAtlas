"""Miniature camera lens, 6 elements, 4.571 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 555.0  # nm
STOP = 1
EPD = 2.53944

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.691218, 0.0192155, 0.00109922, 9.48316e-05, 3.69343e-06, 0.0, 0.0),
    3: (7.005724, 0.00402625, 0.00116981, -0.00142171, 0.00044191, 0.0, 0.0),
    4: (10.777799, -0.0427409, 0.0140113, -0.00572602, 0.000701429, 0.0, 0.0),
    5: (-11.1837, 0.0139587, -0.0125346, 0.00709896, -0.0033618, 0.0, 0.0),
    6: (7.60619, -0.034427, -0.0260086, 0.00815697, -0.0007671, 0.0, 0.0),
    7: (50.0, -0.0506902, 0.00443437, -0.00205814, 0.00313508, 0.0, 0.0),
    8: (-50.0, -0.0204996, 0.00234922, -2.01359e-05, -1.86406e-05, 0.0, 0.0),
    9: (-49.02411, -0.0301805, 0.00123606, -0.000841138, 8.56861e-05, 0.0, 0.0),
    10: (-40.387297, -0.00334541, -0.00090918, 0.00013272, -6.0943e-05, 1.04686e-05, -9.36491e-07),
    11: (-2.728548, 0.00480156, 6.64625e-05, 4.37731e-05, 7.78775e-06, 2.83124e-06, -5.72942e-07),
    12: (-1.48407, -0.00312555, -0.00252466, 0.000130158, 5.39594e-05, 4.2278e-06, -9.45852e-07),
    13: (-9.896071, -0.0113563, 0.000379742, -2.06218e-05, -4.90125e-08, 3.48566e-08, -6.36169e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.37782, None),  # 1
    (2.38739, 0.546934, 1.565),
    (41.62105, 0.123417, None),
    (5.35768, 0.23, 1.632),
    (2.93729, 0.742554, None),  # 5
    (-6.03048, 0.201679, 1.65),
    (-15.1044, 0.222624, None),
    (4.5665, 0.735224, 1.565),
    (3.97988, 0.358686, None),
    (4.04449, 1.176546, 1.565),  # 10
    (-1.85066, 0.510832, None),
    (-2.85482, 0.429356, 1.53),
    (2.45754, 0.5, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.320111, None),  # 15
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
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
lens = build(ROWS, angle=40.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
