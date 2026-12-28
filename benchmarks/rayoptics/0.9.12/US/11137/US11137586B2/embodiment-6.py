"""US11137586B2/embodiment-6: zoom lens, 30 elements, 8.8 to 1020.79 mm, f/1.75 to 5.3. RayOptics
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
STOP = 33

POSITIONS = {  # focal length, F-number, half field, d14, d16, d21, d23, d32
    1: (8.8, 1.75, 32.01, 3.87, 10.21, 284.02, 8.0, 2.99),
    2: (100.0, 1.75, 3.15, 150.98, 10.05, 100.73, 9.6, 37.74),
    3: (1020.79, 5.3, 0.31, 188.46, 10.03, 2.0, 8.27, 100.33),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    15: (-2.0, -4.12865e-07, 1.26593e-06, 8.74667e-08, -2.67796e-08, 3.94668e-09, -3.03007e-10, 6.37487e-12, 8.75925e-13, -8.43915e-14, 3.31947e-15, -7.03012e-17, 1.36796e-18, -3.91084e-20, 5.79644e-22),
    23: (16.038, 1.4824e-08, 1.88802e-07, 2.30878e-09, -4.95211e-11, 1.81659e-12, -1.59588e-14, -2.39785e-15, 9.82595e-17, 2.10561e-18, -1.39189e-19, 1.20846e-21, 1.45831e-23, 3.4394e-26, -3.70179e-27),
    31: (-3.11813, 3.18532e-07, -3.88068e-07, 5.35389e-09, -1.19018e-10, 1.56885e-12, -4.23032e-13, 1.9528e-14, -3.17181e-16, 9.95417e-18, -2.58822e-19, -7.08697e-21, 2.86962e-22, -3.08479e-25, -3.93678e-26),
}  # fmt: skip


def rows(d14, d16, d21, d23, d32):
    """Surfaces 1 to 58: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-1061.37564, 6.0, (1.788001, 47.37)),  # 1
        (437.8837, 2.0, None),
        (446.06598, 23.92188, (1.43387, 95.1)),
        (-622.49493, 0.1989, None),
        (915.3036, 6.0, (1.850259, 32.27)),  # 5
        (608.63429, 1.0, None),
        (471.99209, 19.57807, (1.43387, 95.1)),
        (-884.56718, 24.97986, None),
        (404.12448, 19.24764, (1.43387, 95.1)),
        (-1513.72254, 0.25, None),  # 10
        (295.70647, 15.37006, (1.43387, 95.1)),
        (1140.36416, 1.49921, None),
        (176.82815, 17.53882, (1.43875, 94.66)),
        (396.25334, d14, None),
        (-265.90829, 2.2, (2.0033, 28.27)),  # 15
        (40.28905, d16, None),
        (-48.69408, 1.45, (1.743198, 49.34)),
        (64.90157, 10.15625, (1.89286, 20.36)),
        (-46.65078, 0.94977, None),
        (-43.70695, 2.0, (1.882997, 40.76)),  # 20
        (-238.00409, d21, None),
        (245.70301, 9.91935, (1.729157, 54.68)),
        (-236.88071, d23, None),
        (103.55182, 17.39977, (1.43875, 94.66)),
        (-193.03075, 1.05104, None),  # 25
        (252.55381, 2.6, (1.85478, 24.8)),
        (100.85362, 1.0, None),
        (95.22728, 13.03743, (1.496999, 81.54)),
        (-438.07745, 2.5, (1.85478, 24.8)),
        (523.78139, 0.2, None),  # 30
        (180.13422, 8.54326, (1.603112, 60.64)),
        (-300.14, d32, None),
        (0.0, 5.52545, None),  # 33: stop
        (-107.41243, 1.4, (1.882997, 40.76)),
        (58.33624, 0.49984, None),  # 35
        (40.86521, 3.8108, (1.92286, 18.9)),
        (88.11073, 5.44329, None),
        (-54.21473, 1.7, (1.804, 46.53)),
        (-78.11945, 7.02652, None),
        (93.33051, 1.5, (1.804, 46.53)),  # 40
        (35.84895, 4.89868, (1.84666, 23.87)),
        (78.85313, 5.49, None),
        (-54.59995, 1.5, (1.8919, 37.13)),
        (79.40629, 8.36701, (1.51633, 64.14)),
        (-31.23562, 11.32613, None),  # 45
        (336.41962, 3.58796, (1.517417, 52.43)),
        (-1136.62512, 2.0, None),
        (5113.58495, 1.5, (1.882997, 40.76)),
        (35.4362, 10.23202, (1.48749, 70.23)),
        (-89.05834, 0.2, None),  # 50
        (81.0129, 7.8055, (1.517417, 52.43)),
        (-37.38744, 1.5, (1.882997, 40.76)),
        (-108.00852, 0.2, None),
        (98.80813, 6.5495, (1.539956, 59.46)),
        (-51.28636, 10.0, None),  # 55
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.15)),
        (0.0, 13.29, None),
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
