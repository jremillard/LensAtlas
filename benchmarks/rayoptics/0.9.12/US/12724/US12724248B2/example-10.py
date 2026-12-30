"""Zoom lens, 20 elements, 72.1 to 194.01 mm, f/2.91 to 2.92. RayOptics 0.9.12.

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
    1: (24.7766, 2.0, 18.2253, 37.6931, 23.4301, 8.8226, 10.8374, 6.0634, 1.001646),
    2: (40.8374, 36.7199, 12.8027, 15.7093, 16.1162, 7.6585, 10.6564, 7.4088, 1.000982),
    3: (66.4418, 69.0419, 7.3188, 1.0012, 3.9829, 3.0, 19.3271, 3.3991, 0.9992),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    14: (0.0, -1.66065e-06, -1.03894e-09, -1.37293e-12, 1.54808e-16, 0.0, 0.0, 0.0, 0.0, 0.0),
    21: (0.0, -2.25769e-06, 2.6337e-08, -5.10494e-10, 6.34501e-12, -5.0102e-14, 2.47738e-16, -7.39129e-19, 1.21174e-21, -8.3454e-25),
    25: (5.92, -6.36733e-06, 7.66082e-09, -5.39754e-11, 1.40567e-13, -1.65794e-16, 0.0, 0.0, 0.0, 0.0),
    26: (-0.03905, 7.31884e-07, 4.21926e-09, -3.39511e-11, 9.08068e-14, -1.07352e-16, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d7, d10, d12, d26, d30, d32, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (181.2942, 2.0, 1.7859),  # 1
        (94.9105, 8.0831, 1.437),
        (-1233.3435, 0.1856, None),
        (86.4633, 8.2236, 1.437),
        (-3047.0924, d5, None),  # 5
        (170.8177, 1.5, 1.55032),
        (44.3517, d7, None),
        (-85.2992, 1.1, 1.59282),
        (77.0039, 2.2762, 1.85451),
        (189.2261, d10, None),  # 10
        (51.3426, 2.6924, 1.8707),
        (93.6733, d12, None),
        (0.0, 1.216, None),
        (52.8112, 3.726, 1.8061),
        (134.4106, 0.5399, None),  # 15
        (63.6669, 1.05, 1.8061),
        (27.1092, 7.2701, 1.437),
        (967.1595, 2.7806, None),
        (-87.5299, 2.3283, 1.80809),
        (-48.9605, 1.69, 1.6935),  # 20
        (73.0784, 1.2154, None),
        (47.1479, 8.1226, 1.437),
        (-39.3162, 1.05, 1.85451),
        (-540.976, 0.9596, None),
        (71.0632, 6.6314, 1.7645),  # 25
        (-50.1676, d26, None),
        (-605.2833, 1.9653, 1.86966),
        (-103.6006, 0.15, None),
        (462.1732, 0.8, 1.755),
        (32.085, d30, None),  # 30
        (54.0735, 5.812, 1.651),
        (-91.0799, d32, None),
        (-572.5013, 1.0, 1.437),
        (50.3131, 6.6368, None),
        (-34.8919, 1.0, 1.497),  # 35
        (-213.8124, 29.4117, None),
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
lens = build(table, epd=epd, angle=16.44)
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
