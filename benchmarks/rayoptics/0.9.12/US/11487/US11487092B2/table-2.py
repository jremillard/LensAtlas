"""Zoom lens, 16 elements, 14.311 to 271.972 mm, f/1.932 to 5.3. RayOptics 0.9.12.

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
    1: (1.43119, 1e10, 1.18, 48.117, 17.971, 11.538, 4.247, 7.782),
    2: (5.07532, 1e10, 25.106, 24.191, 2.924, 16.445, 13.42, 8.749),
    3: (27.2014, 1e10, 47.097, 2.2, 1.7, 1.939, 33.999, 3.9),
    4: (1.37113, 100.0, 1.18, 48.117, 17.971, 12.793, 2.993, 7.782),
    5: (5.01674, 3000.0, 25.106, 24.191, 2.924, 16.875, 12.99, 8.749),
    6: (26.5593, 5000.0, 47.097, 2.2, 1.7, 5.642, 30.297, 3.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 8.7075e-06, -1.2667e-08, -2.8952e-12, 1.1447e-13, -1.9398e-16),
    16: (-0.2999, -2.0255e-06, -3.0429e-09, 5.7438e-11, -2.3492e-13, 0.0),
    17: (0.0, 4.7647e-06, 6.4217e-10, 3.7707e-11, -2.1893e-13, 0.0),
    20: (0.0, 1.2776e-07, 4.6327e-08, -1.8737e-10, 7.9e-13, 0.0),
    21: (0.0, 2.0456e-05, 4.9336e-08, -2.9641e-10, 1.001e-12, 0.0),
    28: (0.0, -7.0885e-05, 1.8147e-09, 3.2865e-09, -1.3931e-11, 0.0),
    29: (0.0, -8.0742e-05, -5.1062e-08, 5.159e-09, -2.0415e-11, 0.0),
}  # fmt: skip


def rows(d7, d14, d19, d24, d27, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (322.064, 1.5, 2.0033),  # 1
        (86.821, 9.719, 1.497),
        (-237.177, 0.15, None),
        (97.28, 5.3, 1.497),
        (4894.757, 0.15, None),  # 5
        (55.292, 5.57, 1.7292),
        (188.449, d7, None),
        (1294.217, 0.2, 1.5141),
        (240.0, 1.4, 1.8348),
        (19.512, 7.42, None),  # 10
        (-29.808, 0.9, 1.8042),
        (29.808, 0.665, None),
        (33.287, 3.6, 1.9591),
        (-752.913, d14, None),
        (0.0, 0.6, None),  # 15
        (25.844, 6.0, 1.6188),
        (500.0, 0.2, None),
        (53.299, 0.9, 1.5927),
        (33.492, d19, None),
        (21.172, 5.887, 1.535),  # 20
        (215.956, 0.254, None),
        (45.931, 0.9, 1.9108),
        (15.6, 7.46, 1.437),
        (-31.447, d24, None),
        (65.954, 4.0, 1.8052),  # 25
        (-27.85, 0.9, 1.9108),
        (19.502, d27, None),
        (31.384, 4.26, 1.5891),
        (-528.264, d29, None),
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
lens = build(table, epd=epd, angle=36.997)
out["ih_1"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=11.065)
out["ih_2"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=2.108)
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
