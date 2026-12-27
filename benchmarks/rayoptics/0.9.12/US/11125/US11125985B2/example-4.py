"""US11125985B2/example-4: zoom lens, 29 elements, 28.988 to 100.007 mm, f/2.75 to 2.77. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d17, d25, d28, d36
    1: (28.988, 2.75, 40.1, 1.418, 32.446, 8.706, 22.136),
    2: (100.007, 2.77, None, 58.456, 2.807, 1.917, 1.526),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (0.0, 0.0, 4.5312022e-07, -2.1153428e-08, 1.2109683e-09, -3.5047863e-11, 3.2995463e-13, 7.4716711e-15, -2.5204068e-16, 3.2023101e-18, -6.5183205e-20, 2.5926591e-21, -5.9075748e-23, 6.5226625e-25, -2.8380994e-27),
    16: (0.0, -3.6590163e-07, -7.7052676e-07, 1.7642298e-08, -1.5100805e-09, 5.4051346e-11, -1.4701374e-12, 2.289901e-14, -1.9240653e-16, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    18: (0.0, 2.4032717e-06, 1.5176659e-06, -1.2061942e-07, 2.032133e-08, -1.5276666e-09, 7.7626452e-11, -2.6505983e-12, 5.2198549e-14, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d17, d25, d28, d36):
    """Surfaces 1 to 54: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (179.40446, 2.401, (1.8061, 33.27)),  # 1
        (53.12829, 24.423, None),
        (-118.61394, 2.4, (1.618, 63.33)),
        (297.65197, 1.476, None),
        (104.98393, 4.999, (1.85478, 24.8)),  # 5
        (156.30951, 1.491, None),
        (124.08605, 14.124, (1.437, 95.1)),
        (-165.27881, 0.12, None),
        (145.94039, 1.5, (1.80518, 25.46)),
        (94.45591, 15.234, None),  # 10
        (66.28029, 10.971, (1.437, 95.1)),
        (459.46902, 1.199, None),
        (99.05893, 2.419, (1.56732, 42.82)),
        (71.59016, 13.255, (1.437, 95.1)),
        (-258.08644, 0.2, None),  # 15
        (81.42063, 4.0, (1.59551, 39.24)),
        (189.05194, d17, None),
        (144.97847, 1.2, (1.7725, 49.6)),
        (28.55789, 8.123, None),
        (-43.47029, 1.01, (1.59282, 68.62)),  # 20
        (78.74006, 1.301, (2.001, 29.13)),
        (92.67835, 0.2, None),
        (55.69741, 10.209, (1.71736, 29.52)),
        (-23.46498, 1.0, (2.001, 29.13)),
        (-68.73935, d25, None),  # 25
        (-56.13694, 1.009, (1.497, 81.54)),
        (168.95596, 2.249, (1.89286, 20.36)),
        (282.07846, d28, None),
        (0.0, 1.484, None),  # 29: stop
        (-1404.1923, 2.799, (1.91082, 35.25)),  # 30
        (-91.67441, 0.119, None),
        (151.78541, 2.456, (1.59282, 68.62)),
        (-1033.62353, 0.12, None),
        (69.35987, 9.964, (1.59282, 68.62)),
        (-46.83861, 1.199, (1.8485, 43.79)),  # 35
        (419.78193, d36, None),
        (53.91977, 8.686, (1.437, 95.1)),
        (-120.8172, 0.12, None),
        (181.74734, 3.076, (1.85896, 22.73)),
        (-340.11411, 0.12, None),  # 40
        (42.06962, 5.049, (1.62041, 60.29)),
        (134.06504, 1.508, None),
        (246.84465, 1.2, (1.91082, 35.25)),
        (22.29736, 7.92, (1.58913, 61.13)),
        (72.11072, 0.603, None),  # 45
        (66.34603, 10.805, (1.72916, 54.68)),
        (-24.7702, 1.2, (1.85883, 30)),
        (36.46723, 11.137, None),
        (-24.14321, 1.199, (1.80518, 25.46)),
        (-30.40404, 0.12, None),  # 50
        (123.45783, 4.38, (1.80518, 25.46)),
        (-116.53619, 1.0, None),
        (0.0, 2.62, (1.5168, 64.2)),
        (0.0, 35.771, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
