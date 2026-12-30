"""Miniature camera lens, 6 elements, 5.99 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.46994

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0853, -0.0042841, 0.0027589, -0.0076036, 0.01227, -0.010694, 0.0042381, -0.00069338),
    2: (-100.9673, -0.033007, 0.11977, -0.20877, 0.21753, -0.1302, 0.041226, -0.0053683),
    3: (-93.15, -0.055033, 0.13039, -0.2386, 0.32599, -0.23204, 0.075475, -0.0083331),
    4: (0.1245, -0.01962, -0.019359, 0.025681, 0.22384, -0.28262, 0.21826, -0.10568),
    6: (-0.5707, -0.0189, -0.20146, 0.4328, -0.18454, 0.30166, -0.424, 0.15049),
    7: (0.3145, -0.019248, -0.15814, 0.21738, 0.50115, -1.1644, 1.277, -0.59426),
    8: (-26.3178, -0.010849, -0.033248, -0.16642, 0.46097, -0.5407, 0.35146, -0.087642),
    9: (2.6764, 0.0054697, -0.047406, 0.0039359, -0.050662, 0.15938, -0.16899, 0.062711),
    10: (3.092, 0.037972, -0.19682, 0.14338, -0.096555, 0.064659, -0.044173, 0.02033),
    11: (2.5408, 0.0665, -0.17803, 0.14917, -0.080808, 0.029231, -0.0041771, -0.00013647),
    12: (-0.3286, 0.0013586, -0.00602, 0.0092154, -0.004778, 0.001478, -0.00023766, 1.535e-05),
    13: (3.8072, -0.056417, 0.011684, -0.0012552, -0.00013165, 0.00013276, -4.4857e-05, 5.7347e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7101, 0.8795, 1.55),  # 1
    (-11.1846, 0.0613, None),
    (-72.6932, 0.21, 1.67),
    (3.3585, 0.1979, None),
    (0.0, 0.0482, None),  # 5
    (3.0193, 0.21, 1.55),
    (2.3218, 0.3716, None),
    (-8.178, 0.3312, 1.65),
    (-3.6506, 0.9659, None),
    (-2.4857, 0.2103, 1.55),  # 10
    (-4.7599, 0.9037, None),
    (-2.8586, 0.3337, 1.55),
    (-9.9392, 0.2882, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.2884, None),  # 15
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
lens = build(ROWS, angle=23.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
