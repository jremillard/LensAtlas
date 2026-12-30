"""Zoom lens, 20 elements, 72.1 to 193.99 mm, f/2.89 to 2.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # entrance pupil diameter, d5, d7, d10, d12, d26, d30, d32, d38
    1: (24.9481, 2.0, 20.6835, 20.9485, 35.1953, 9.1811, 9.2674, 7.4198, 1.001099),
    2: (40.9653, 36.0413, 11.6711, 9.3714, 21.7428, 7.9196, 10.7125, 7.2374, 1.001003),
    3: (66.2082, 65.842, 7.9435, 1.0765, 3.967, 3.0, 19.8672, 3.0, 1.002093),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    14: (0.0, -1.1023e-06, -9.99562e-10, -5.53302e-13, -9.32887e-16, 0.0, 0.0, 0.0, 0.0, 0.0),
    21: (0.0, -1.86856e-06, 1.51885e-08, -3.06851e-10, 4.0196e-12, -3.36058e-14, 1.75562e-16, -5.49616e-19, 9.36114e-22, -6.62538e-25),
    25: (4.60672, -7.38667e-06, 5.16045e-09, -4.30823e-11, 1.16271e-13, -1.13112e-16, 0.0, 0.0, 0.0, 0.0),
    26: (-0.09347, 6.88676e-07, 2.13286e-09, -2.54086e-11, 6.76309e-14, -4.70648e-17, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d7, d10, d12, d26, d30, d32, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (141.2907, 2.0, 1.7859),  # 1
        (78.5442, 8.4435, 1.437),
        (1360.7267, 0.15, None),
        (84.8004, 8.6277, 1.437),
        (-1025.9829, d5, None),  # 5
        (181.1409, 1.5, 1.437),
        (37.9941, d7, None),
        (-78.3743, 1.1, 1.55032),
        (66.4524, 2.3171, 1.85883),
        (138.0369, d10, None),  # 10
        (57.8274, 2.1068, 1.8707),
        (83.669, d12, None),
        (0.0, 1.2, None),
        (43.95, 4.7623, 1.8061),
        (200.8178, 2.2132, None),  # 15
        (58.7301, 1.05, 1.8061),
        (23.5181, 7.1853, 1.437),
        (131.9068, 3.4301, None),
        (-87.9056, 2.4227, 1.80809),
        (-45.7293, 1.69, 1.6935),  # 20
        (69.328, 1.0246, None),
        (46.7321, 7.8989, 1.437),
        (-41.9129, 1.05, 1.85451),
        (-415.3089, 0.15, None),
        (62.7044, 6.8733, 1.7645),  # 25
        (-50.434, d26, None),
        (-789.9499, 1.7989, 1.86966),
        (-134.0792, 0.3883, None),
        (471.8729, 0.8, 1.755),
        (33.106, d30, None),  # 30
        (70.2158, 5.8642, 1.651),
        (-68.1983, d32, None),
        (-335.2804, 1.0, 1.437),
        (59.339, 6.32, None),
        (-36.1086, 1.0, 1.497),  # 35
        (-196.0569, 29.4378, None),
        (0.0, 2.5, 1.5168),
        (0.0, d38, None),  # 38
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
lens = build(table, epd=epd, angle=16.405)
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
print(json.dumps(out))
