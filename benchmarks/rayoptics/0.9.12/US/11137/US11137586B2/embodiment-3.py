"""US11137586B2/embodiment-3: zoom lens, 29 elements, 8.25 to 866.25 mm, f/1.75 to 4.67. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d14, d21, d28, d32
    1: (8.25, 1.75, 33.69, 3.19, 294.25, 1.5, 4.46),
    2: (100.0, 1.75, 3.15, 160.44, 98.52, 7.51, 36.93),
    3: (866.25, 4.67, 0.36, 198.84, 4.0, 17.59, 82.98),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    15: (1.22862, 3.45811e-07, 9.75661e-07, 1.23798e-07, -2.9272e-08, 4.08618e-09, -3.07531e-10, 6.23142e-12, 8.922e-13, -8.49263e-14, 3.3389e-15, -7.13714e-17, 1.39558e-18, -3.86742e-20, 5.56108e-22),
    23: (4.27474, 2.92285e-08, 4.42986e-07, 1.27192e-09, -8.23029e-11, 2.28076e-12, -4.49509e-14, 2.99151e-17, 2.69234e-17, 1.01128e-18, -2.93257e-20, -1.59757e-21, 4.7348e-23, -4.98206e-26, -4.98474e-27),
    31: (0.444427, -1.51552e-07, -1.38238e-07, -1.34038e-09, 5.46001e-11, -3.41887e-12, -3.34795e-13, 3.31026e-14, -1.25473e-15, 1.56502e-17, 7.96776e-19, -3.00082e-20, -1.22205e-22, 1.73545e-23, -1.9072e-25),
}  # fmt: skip


def rows(d14, d21, d28, d32):
    """Surfaces 1 to 58: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 5.0, (1.51633, 64.14)),  # 1
        (0.0, 8.0, None),
        (-998.22466, 6.0, (1.788001, 47.37)),
        (311.1599, 1.8, None),
        (309.33731, 25.8842, (1.43387, 95.1)),  # 5
        (-853.38024, 0.2, None),
        (541.97521, 17.04207, (1.43387, 95.1)),
        (-951.12069, 24.68771, None),
        (382.03397, 19.41205, (1.43387, 95.1)),
        (-1541.37175, 0.25, None),  # 10
        (299.41393, 17.10177, (1.43387, 95.1)),
        (2560.82051, 1.49828, None),
        (204.14134, 15.04713, (1.43387, 95.1)),
        (455.53191, d14, None),
        (9143.18075, 2.2, (2.0033, 28.27)),  # 15
        (37.53058, 13.58442, None),
        (-37.55847, 1.45, (1.754999, 52.32)),
        (400.99468, 8.95884, (1.89286, 20.36)),
        (-38.90124, 1.50583, None),
        (-38.88617, 2.0, (1.882997, 40.76)),  # 20
        (-108.1778, d21, None),
        (129.34578, 12.40474, (1.729157, 54.68)),
        (-224.28722, 7.98847, None),
        (-1234.31437, 10.08082, (1.43875, 94.66)),
        (-106.01195, 0.46255, None),  # 25
        (643.60139, 2.6, (1.85478, 24.8)),
        (103.15549, 10.31357, (1.496999, 81.54)),
        (1263.01077, d28, None),
        (277.90353, 2.5, (1.85478, 24.8)),
        (160.05144, 0.2, None),  # 30
        (101.14903, 11.25728, (1.603112, 60.64)),
        (-288.32745, d32, None),
        (0.0, 5.20414, None),  # 33: stop
        (-126.43417, 1.4, (1.882997, 40.76)),
        (49.48874, 0.85812, None),  # 35
        (40.23871, 3.65091, (1.92286, 18.9)),
        (91.12081, 5.42209, None),
        (-47.98001, 1.7, (1.804, 46.53)),
        (-59.08405, 7.25165, None),
        (64.42205, 1.5, (1.804, 46.53)),  # 40
        (31.25734, 3.57744, (1.84666, 23.87)),
        (54.86605, 9.93462, None),
        (-37.937, 1.5, (1.8919, 37.13)),
        (206.58346, 7.03923, (1.51633, 64.14)),
        (-30.15528, 9.53044, None),  # 45
        (319.3262, 4.93362, (1.517417, 52.43)),
        (-52.26221, 1.3998, None),
        (-104.67191, 1.5, (1.882997, 40.76)),
        (34.42737, 10.16368, (1.48749, 70.23)),
        (-79.95092, 0.2, None),  # 50
        (152.08205, 6.76563, (1.517417, 52.43)),
        (-38.44946, 1.5, (1.882997, 40.76)),
        (-87.11748, 0.2, None),
        (62.55066, 6.92712, (1.539956, 59.46)),
        (-59.81625, 10.0, None),  # 55
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.15)),
        (0.0, 13.28, None),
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
