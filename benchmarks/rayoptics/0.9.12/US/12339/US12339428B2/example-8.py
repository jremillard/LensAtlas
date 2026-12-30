"""Zoom lens, 19 elements, 24.7 to 194 mm, f/4.12 to 6.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # entrance pupil diameter, d5, d13, d21, d28, d31, d35
    1: (5.99394, 1.5, 15.4968, 10.63532, 8.8967, 9.31183, 9.29998),
    2: (8.66103, 18.2917, 10.23739, 4.97092, 4.43383, 19.43911, 20.642908),
    3: (16.5713, 34.70486, 4.55937, 1.81398, 5.19646, 21.83341, 36.833304),
    4: (29.8847, 54.28408, 1.5, 1.5, 1.51052, 25.83333, 40.300709),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.54661e-06, 1.57681e-08, -1.62633e-10, 6.99665e-13),
    28: (0.0, 2.83706e-05, -3.41484e-08, 2.83345e-10, -4.50609e-13),
    31: (0.0, -4.2477e-06, 6.21761e-08, -2.79037e-10, 4.34156e-13),
}  # fmt: skip


def rows(d5, d13, d21, d28, d31, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (119.2532, 2.0, 1.902),  # 1
        (75.474, 6.1889, 1.49782),
        (-685.9404, 0.1, None),
        (62.0223, 5.1009, 1.59319),
        (237.4793, d5, None),  # 5
        (153.6662, 1.5, 1.816),
        (15.5464, 4.2474, None),
        (-40.2333, 1.5002, 1.8485),
        (79.6309, 0.1006, None),
        (32.2669, 3.598, 1.80809),  # 10
        (-38.3529, 0.7346, None),
        (-22.0127, 1.5, 1.8485),
        (-91.6465, d13, None),
        (0.0, 1.5, None),
        (44.529, 2.6559, 1.743972),  # 15
        (-81.3774, 0.7, None),
        (33.2106, 3.4046, 1.940752),
        (19.5338, 3.9016, 1.508752),
        (-65.3422, 1.3372, None),
        (-26.7545, 1.5, 1.730111),  # 20
        (-101.6153, d21, None),
        (33.103, 6.103, 1.487502),
        (-28.7765, 0.1, None),
        (-116.0123, 3.4598, 1.507497),
        (-28.0491, 1.5, 1.910214),  # 25
        (-237.5876, 0.2542, None),
        (95.5133, 3.1295, 1.611115),
        (-51.74, d28, None),
        (333.8201, 3.4464, 1.80809),
        (-49.9705, 1.5, 1.743986),  # 30
        (31.2247, d31, None),
        (-27.4502, 1.5, 1.53118),
        (-59.8926, 0.1, None),
        (164.9552, 2.6581, 1.749763),
        (-519.6427, d35, None),  # 35
    ]


def build(table, epd=1.0, angle=0.0, distance=1e10):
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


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
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=42.5046)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
