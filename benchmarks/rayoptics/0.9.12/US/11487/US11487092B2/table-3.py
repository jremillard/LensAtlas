"""Zoom lens, 16 elements, 14.305 to 271.978 mm, f/1.931 to 5.245. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # entrance pupil diameter, from F/10, not given, object distance, d7, d14, d19, d24, d27, d29
    1: (1.43064, 1e10, 1.18, 48.117, 15.603, 8.041, 3.124, 12.839),
    2: (5.08253, 1e10, 25.106, 24.191, 2.2, 12.559, 14.028, 10.821),
    3: (27.209, 1e10, 47.097, 2.2, 1.7, 1.817, 32.19, 3.9),
    4: (1.38728, 100.0, 1.18, 48.117, 15.603, 8.847, 2.318, 12.839),
    5: (5.0457, 3000.0, 25.106, 24.191, 2.2, 12.869, 13.718, 10.821),
    6: (27.9547, 5000.0, 47.097, 2.2, 1.7, 4.715, 29.292, 3.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 8.7075e-06, -1.2667e-08, -2.8952e-12, 1.1447e-13, -1.9398e-16),
    16: (-0.4064, -3.2629e-06, -4.8867e-09, 6.0483e-11, -1.3813e-13, 0.0),
    17: (0.0, 2.8777e-06, -2.3898e-09, 3.9409e-11, -8.9855e-14, 0.0),
    20: (0.0, 1.7784e-05, 1.2365e-08, -1.0645e-10, 1.089e-13, 0.0),
    21: (0.0, 4.017e-05, 3.676e-08, -1.155e-10, -2.0618e-13, 0.0),
    28: (0.0, -3.92e-06, -1.602e-08, 6.3681e-11, -8.3165e-13, 0.0),
    29: (0.0, 1.6386e-05, -2.7853e-08, 1.5934e-11, -8.5915e-13, 0.0),
}  # fmt: skip


def rows(d7, d14, d19, d24, d27, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (167.37, 1.5, 2.0033),  # 1
        (71.267, 9.933, 1.497),
        (-507.735, 0.15, None),
        (72.599, 5.3, 1.497),
        (262.161, 0.15, None),  # 5
        (59.47, 5.57, 1.7292),
        (211.054, d7, None),
        (1294.217, 0.2, 1.5141),
        (240.0, 1.4, 1.8348),
        (19.629, 7.42, None),  # 10
        (-29.868, 0.9, 1.8042),
        (29.868, 0.665, None),
        (33.614, 3.6, 1.9591),
        (-316.842, d14, None),
        (0.0, 0.6, None),  # 15
        (23.692, 6.0, 1.6188),
        (500.0, 0.2, None),
        (37.355, 0.9, 1.8467),
        (23.756, d19, None),
        (25.244, 6.944, 1.535),  # 20
        (34.077, 0.212, None),
        (21.538, 0.9, 1.9108),
        (15.602, 7.981, 1.497),
        (-37.052, d24, None),
        (382.322, 4.012, 1.8052),  # 25
        (-21.857, 0.9, 1.9108),
        (21.738, d27, None),
        (52.74, 4.431, 1.5891),
        (-44.687, d29, None),
        (0.0, 1.2, 1.5163),  # 30
        (0.0, 1.0, None),  # 31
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
epd, distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=37.407)
out["ih_1"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=11.007)
out["ih_2"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=2.125)
out["ih_3"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd, distance=distance)
out["bf_4"] = focus(lens)
epd, distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, epd=epd, distance=distance)
out["bf_5"] = focus(lens)
epd, distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, epd=epd, distance=distance)
out["bf_6"] = focus(lens)
print(json.dumps(out))
