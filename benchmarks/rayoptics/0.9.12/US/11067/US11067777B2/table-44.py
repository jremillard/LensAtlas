"""Miniature camera lens, 7 elements, 0.94 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.465807

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (9.0231, -0.0065692, 6.2664e-05, 1.3477e-05, -4.5606e-07, -3.565e-08, 0.0),
    2: (-0.6116, 0.0050796, -0.015078, 0.011813, -0.0040884, 2.1724e-05, 0.0),
    3: (-28.7931, -0.027414, -0.035146, -0.022329, 0.010617, 4.4228e-24, 0.0),
    4: (77.4302, -0.0043537, -0.04332, -0.048095, 0.43622, 0.0, 0.0),
    5: (-40.2447, -0.018064, 0.0075565, 0.078484, 0.29868, 0.0, 0.0),
    6: (-56.2951, 0.012704, -0.005571, 0.18612, 0.075489, 0.0, 0.0),
    8: (-1.0946, -0.026471, -0.053383, 0.031618, 0.028483, 0.0, 0.0),
    9: (1.9271, -0.01024, -0.035852, 0.0031558, 0.070322, 0.0, 0.0),
    10: (2.6332, -0.0023697, 0.10531, 0.11544, 0.31586, 0.0, 0.0),
    11: (60.7697, 0.033597, 0.022291, 0.0066648, -0.014269, 0.0, 0.0),
    12: (3.9455, -0.030742, -0.018466, -0.016402, -0.020673, 0.0, 0.0),
    13: (3.3999, -0.081153, 0.041905, 0.025951, 0.013855, 0.0, 0.0),
    14: (0.445, -0.20225, -0.67602, 0.52265, -0.94443, 1.8758, -0.98445),
    15: (74.9201, 0.13407, -0.8273, 0.81065, -0.35203, 0.072084, -0.0056781),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.7471, 0.3729, 1.54),  # 1
    (0.9337, 2.7013, None),
    (5.2783, 0.7144, 1.55),
    (-7.6363, 0.0629, None),
    (-3.6283, 0.2567, 1.67),  # 5
    (-5.1152, 0.036, None),
    (0.0, 0.0775, None),
    (1.7079, 0.619, 1.55),
    (-1.9637, 0.4838, None),
    (-1.6379, 0.23, 1.67),  # 10
    (6.7637, 0.03, None),
    (2.2315, 0.5534, 1.54),
    (-2.5082, 0.5047, None),
    (139.1335, 0.23, 1.67),
    (9.6216, 0.3273, None),  # 15
    (0.0, 0.0, None),
    (0.0, 0.3, None),  # 17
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
lens = build(ROWS, angle=66.4)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
