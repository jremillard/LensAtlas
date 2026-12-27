"""US8264779B2/example-1: zoom lens, 19 elements, 7.85 to 108.51 mm, f/1.85 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d15, d22, d29, d34
    1: (7.85, 1.85, 38.59, 1.5, 41.03, 19.03, 0.96, 13.48, 10.98),
    2: (17.74, 2.7, None, 12.31, 29.07, 10.39, 10.75, 17.81, 6.66),
    3: (108.51, 4.0, None, 40.79, 4.38, 9.37, 7.98, 15.24, 9.23),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    9: (0.276765, -8.49536e-06, -1.72987e-05, -1.17345e-06, -4.96486e-07, 1.10811e-07, -1.95692e-09, -2.08493e-09, 1.29891e-10, 1.14142e-11, -1.08351e-12),
    16: (-0.472506, 9.95469e-06, 4.61917e-06, 7.64657e-07, -7.95137e-08, 1.23783e-08, -5.3948e-10, -1.13614e-10, 1.17205e-11, 9.65869e-14, -3.16031e-14),
    18: (-9.59955, -1.31127e-05, 2.12221e-05, 1.81866e-07, -2.63183e-07, 1.49153e-08, 1.17849e-09, -1.58846e-10, 1.29976e-11, -2.75726e-13, -1.64464e-14),
    25: (35.1798, 5.38623e-06, 1.33372e-05, -6.86367e-07, 1.2837e-07, 8.26172e-09, 2.06977e-09, -1.54024e-09, 1.92762e-10, -4.671e-12, -2.44507e-13),
    30: (-0.0236783, -3.5354e-06, -5.08054e-06, 1.87389e-07, -5.61272e-08, -2.02855e-09, 2.53542e-09, -2.3851e-10, 3.59195e-12, 2.33887e-13, 2.69804e-16),
}  # fmt: skip


def rows(d7, d14, d15, d22, d29, d34):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (83.736, 1.7, (2.0033, 28.3)),  # 1
        (52.873, 8.0, (1.43875, 95)),
        (760.443, 0.1, None),
        (70.211, 4.0, (1.43875, 95)),
        (270.478, 0.1, None),  # 5
        (48.129, 5.4, (1.618, 63.3)),
        (231.837, d7, None),
        (-525.607, 0.85, (1.883, 40.8)),
        (13.087, 6.5, None),
        (-36.178, 2.2, (1.84666, 23.9)),  # 10
        (-19.957, 0.65, (1.741, 52.6)),
        (34.277, 0.71, None),
        (27.096, 2.65, (1.84666, 23.9)),
        (389.639, d14, None),
        (0.0, d15, None),  # 15: stop
        (15.511, 4.5, (1.8044, 39.6)),
        (84.076, 2.24, None),
        (32.873, 1.0, (2.0033, 28.3)),
        (12.308, 2.23, None),
        (15.965, 0.8, (1.80809, 22.8)),  # 20
        (13.364, 4.4, (1.497, 81.5)),
        (-38.108, d22, None),
        (-27.732, 0.9, (1.497, 81.5)),
        (19.982, 1.51, None),
        (125.427, 1.2, (1.94595, 18)),  # 25
        (191.066, 0.49, None),
        (33.711, 3.5, (1.497, 81.5)),
        (-19.761, 0.6, (1.834, 37.2)),
        (-29.816, d29, None),
        (23.472, 2.5, (1.48749, 70.2)),  # 30
        (74.193, 1.39, None),
        (72.522, 4.0, (1.497, 81.5)),
        (-23.195, 0.65, (1.834, 37.2)),
        (-42.15, d34, None),
        (0.0, 2.46, (1.51633, 64.1)),  # 35
        (0.0, 2.11, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
