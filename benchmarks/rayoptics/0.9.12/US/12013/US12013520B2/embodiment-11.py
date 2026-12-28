"""US12013520B2/embodiment-11: zoom lens, 29 elements, 8.41 to 168.18 mm, f/3.03 to 4.96. RayOptics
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
STOP = 31

POSITIONS = {  # focal length, F-number, half field, d15, d22, d25, d30
    1: (8.41, 3.03, 47.73, 0.7, 37.82, 13.11, 15.82),
    2: (42.05, 3.02, 12.41, 42.3, 3.31, 17.2, 4.65),
    3: (168.18, 4.96, 3.15, 54.93, 3.16, 1.68, 7.67),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (1.99982, -1.20757e-06, 1.89404e-06, -1.47427e-07, 8.65498e-09, -4.68546e-11, -1.75293e-11, 7.2809e-13, -7.00492e-15, -1.1584e-16, -3.32555e-19, 7.73179e-20, 4.96067e-22, -4.16276e-23, 3.6577e-25),
    8: (1.32032, -6.01914e-08, 1.09313e-06, 1.89485e-08, -4.74443e-09, 4.83312e-10, -2.57852e-11, 7.02322e-13, -4.41073e-15, -2.51087e-16, 6.33335e-18, -1.58513e-19, 8.6243e-21, -2.31238e-22, 2.1435e-24),
    16: (1.99969, 3.76275e-06, 1.35996e-05, -2.52945e-06, 6.82628e-07, -1.36067e-07, 1.7027e-08, -2.35939e-09, 5.75227e-10, -9.70304e-11, 7.92934e-12, -1.13653e-13, -3.44541e-14, 2.89879e-15, -7.75048e-17),
    26: (1.99998, 0.0, -2.67652e-06, 0.0, 1.80427e-09, 0.0, -2.11742e-12, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d15, d22, d25, d30):
    """Surfaces 1 to 53: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (500.33, 2.7, (1.801, 35)),  # 1
        (39.955, 26.31, None),
        (-89.311, 2.1, (1.804, 46.5)),
        (-1001.878, 0.15, None),
        (109.581, 4.42, (1.92286, 20.9)),  # 5
        (221.045, 1.98, None),
        (126.427, 12.71, (1.497, 81.5)),
        (-92.943, 6.32, None),
        (102.627, 2.0, (1.7888, 28.4)),
        (49.877, 18.2, (1.43875, 94.7)),  # 10
        (-212.942, 0.28, None),
        (242.159, 10.64, (1.43387, 95.1)),
        (-94.489, 0.28, None),
        (79.565, 7.49, (1.76385, 48.5)),
        (606.043, d15, None),  # 15
        (736.595, 0.95, (2.001, 29.1)),
        (15.859, 4.13, None),
        (-121.808, 7.1, (1.85896, 22.7)),
        (-12.201, 0.7, (1.883, 40.8)),
        (68.231, 0.3, None),  # 20
        (29.019, 2.8, (1.6398, 34.5)),
        (186.432, d22, None),
        (-30.936, 0.8, (1.755, 52.3)),
        (39.519, 2.7, (1.85478, 24.8)),
        (1479.033, d25, None),  # 25
        (110.426, 4.35, (1.64, 60.1)),
        (-74.651, 0.2, None),
        (85.876, 5.82, (1.56732, 42.8)),
        (-40.515, 1.0, (2.001, 29.1)),
        (-79.241, d30, None),  # 30
        (0.0, 2.05, None),  # 31: stop
        (67.917, 8.66, (1.65412, 39.7)),
        (-78.497, 1.2, (1.59522, 67.7)),
        (33.485, 0.74, None),
        (24.957, 7.52, (1.65412, 39.7)),  # 35
        (-148.575, 1.0, (2.001, 29.1)),
        (39.831, 10.0, None),
        (1225.184, 3.15, (1.62004, 36.3)),
        (-57.151, 2.12, None),
        (132.387, 1.0, (2.0509, 26.9)),  # 40
        (48.962, 8.39, (1.5927, 35.3)),
        (-45.628, 0.2, None),
        (261.968, 6.7, (1.59522, 67.7)),
        (-19.625, 1.0, (1.883, 40.8)),
        (160.519, 1.29, None),  # 45
        (51.363, 7.69, (1.43875, 94.7)),
        (-29.546, 1.15, (2.0033, 28.3)),
        (-258.944, 2.86, None),
        (478.39, 7.34, (1.5927, 35.3)),
        (-32.249, 5.0, None),  # 50
        (0.0, 63.04, (1.60859, 46.4)),
        (0.0, 8.7, (1.51633, 64.2)),
        (0.0, 15.32, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
