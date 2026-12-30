"""Miniature camera lens, 5 elements, 3.792 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.72364

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.38517, -0.016972, 0.1265, -0.40167, 0.68014, -0.97225, 0.78384, -0.35007),
    3: (90.011, -0.027127, -0.22077, 1.1309, -3.0733, 4.2097, -3.2124, 1.0923),
    4: (59.033, 0.0257, 0.11455, 0.10194, -0.25828, -0.37123, 0.9508, -0.35001),
    5: (9.2962, -0.070547, 1.1925, -6.2743, 20.963, -41.933, 45.851, -21.399),
    6: (35.655, -0.25328, 0.45497, -3.4057, 13.097, -25.856, 26.243, -10.887),
    7: (53.981, -0.20843, -0.053239, 0.40933, -0.76489, 1.0456, -0.6698, 0.14298),
    8: (25.149, -0.080853, 0.061912, -0.12982, 0.13265, -0.060942, 0.013142, -0.0010905),
    9: (-0.98815, 0.23952, -0.22685, 0.18183, -0.09205, 0.027484, -0.0044513, 0.00029987),
    10: (-10.902, -0.063171, 0.030124, -0.0056924, 0.00078081, -0.00013853, 1.954e-05, -1.1346e-06),
    11: (-15.143, -0.076926, 0.035536, -0.014818, 0.0037999, -0.00059588, 5.4444e-05, -2.1826e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.261, None),  # 1
    (1.293, 0.541, 1.5446),
    (22.753, 0.051, None),
    (12.548, 0.215, 1.6614),
    (2.627, 0.444, None),  # 5
    (-8.108, 0.244, 1.6614),
    (-8.927, 0.478, None),
    (-12.468, 0.596, 1.5446),
    (-1.257, 0.361, None),
    (-1.518, 0.279, 1.5444),  # 10
    (3.053, 0.4, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.382, None),  # 13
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
lens = build(ROWS, angle=39.56)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
