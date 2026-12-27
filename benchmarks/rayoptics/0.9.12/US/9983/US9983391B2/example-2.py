"""US9983391B2/example-2: zoom lens, 20 elements, 9.27 to 130.951 mm, f/4.11 to 5.77. RayOptics
0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d24, d27, d33, d35
    1: (9.26996, 4.11, 42.64659, 2.1, 25.78504, 4.77009, 1.34602, 1.22984, 14.049138),
    2: (18.00205, 5.14, None, 13.14641, 15.86682, 4.77089, 1.34523, 13.40455, 14.048585),
    3: (35.14141, 5.77, None, 27.04732, 9.4665, 3.65901, 2.45711, 22.49406, 14.048807),
    4: (79.50027, 5.77, None, 40.02188, 3.71398, 3.0, 3.11612, 33.05903, 14.04806),
    5: (130.95058, 5.77, None, 46.57745, 1.5, 4.76972, 1.3464, 37.86288, 14.047503),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (10.0, 6.84259e-05, -6.52908e-07, 2.89592e-09, -3.59067e-12, -4.7083e-14),
    12: (4.3446, 8.80293e-06, -8.24015e-08, -1.99203e-09, 1.93534e-11, 0.0),
    25: (0.0, -2.50506e-05, 4.23962e-08, -1.01207e-09, 1.78131e-11, 0.0),
    35: (0.0, 3.13362e-05, -1.05523e-07, 3.01765e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d24, d27, d33, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (132.6359, 1.635, (1.90366, 31.27)),  # 1
        (42.6997, 8.1417, (1.49782, 82.57)),
        (-325.2613, 0.1, None),
        (44.4637, 4.7551, (1.816, 46.59)),
        (265.627, d5, None),  # 5
        (500.0, 1.0, (1.851348, 40.1)),
        (8.2943, 5.0608, None),
        (-14.5917, 1.0, (1.883, 40.66)),
        (-53.0958, 0.45, None),
        (120.6169, 3.863, (1.80809, 22.74)),  # 10
        (-13.4596, 1.0, (1.851348, 40.1)),
        (-30.3078, d12, None),
        (0.0, 1.0, None),  # 13: stop
        (19.4243, 1.0, (2.00069, 25.46)),
        (15.0112, 2.4393, (1.58313, 59.42)),  # 15
        (2147.1305, 0.4959, None),
        (19.1055, 4.6119, (1.48749, 70.32)),
        (-104.4778, 1.8, None),
        (-34.2822, 1.849, (1.95, 29.37)),
        (-12.0, 1.0, (1.804, 46.6)),  # 20
        (50.0687, 1.8, None),
        (29.0599, 2.9395, (1.51742, 52.2)),
        (-11.403, 1.0, (2.00069, 25.46)),
        (-23.5616, d24, None),
        (18.2398, 1.0, (1.83441, 37.28)),  # 25
        (10.5163, 3.4843, (1.48749, 70.32)),
        (-26.7878, d27, None),
        (-35.5672, 1.0, (1.883, 40.66)),
        (22.0346, 2.5669, None),
        (34.439, 1.0276, (1.5927, 35.27)),  # 30
        (57.9072, 0.214, None),
        (20.8607, 1.9156, (1.5927, 35.27)),
        (101.2362, d33, None),
        (4642.0718, 1.2942, (1.58313, 59.46)),
        (-45.6613, d35, None),  # 35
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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
