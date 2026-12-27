"""US8564711B2/example-3: zoom lens, 11 elements, 4.55 to 104.67 mm, f/3.05 to 7. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d18, d20, d22
    1: (4.55, 3.05, 44.515, 0.31, 17.18, 3.54, 2.37, 5.25),
    2: (9.26, 3.99, None, 5.05, 10.03, 6.34, 5.51, 4.36),
    3: (21.1, 5.12, None, 13.23, 5.43, 10.48, 7.02, 3.06),
    4: (50.06, 6.36, None, 21.73, 3.32, 11.61, 10.55, 0.74),
    5: (104.67, 7.0, None, 26.7, 0.9, 9.68, 15.16, 1.04),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 1.29e-05, 1.45e-05, -2.67e-06, 7.32e-08),
    10: (0.0, -7.6e-05, 1.28e-05, -2.05e-06, 6.34e-08),
    14: (0.0, -2.65e-04, 1.33e-05, -1.55e-06, 4.8e-08),
    15: (0.0, 3.01e-04, 1.59e-05, -2.08e-06, 7.3e-08),
    21: (0.0, 3.59e-05, -3.3e-05, 1.47e-06, -2.92e-08),
    22: (0.0, 2.99e-04, -4.04e-05, 1.63e-06, -2.87e-08),
}  # fmt: skip


def rows(d6, d12, d18, d20, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (45.622, 1.0, (1.91082, 35.25)),  # 1
        (25.376, 0.1, None),
        (26.504, 3.35, (1.497, 81.54)),
        (-202.144, 0.15, None),
        (20.762, 2.72, (1.497, 81.54)),  # 5
        (103.805, d6, None),
        (67.214, 0.4, (1.883, 40.76)),
        (5.625, 3.05, None),
        (-9.891, 0.45, (1.7425, 49.27)),
        (31.018, 0.36, None),  # 10
        (20.003, 1.45, (1.94595, 17.98)),
        (-48.069, d12, None),
        (0.0, 0.3, None),  # 13: stop
        (7.119, 2.7, (1.58313, 59.46)),
        (-57.504, 0.94, None),  # 15
        (22.237, 0.84, (1.90366, 31.32)),
        (5.353, 2.4, (1.51633, 64.14)),
        (-10.877, d18, None),
        (-31.402, 0.4, (1.51633, 64.14)),
        (9.037, d20, None),  # 20
        (19.309, 2.5, (1.4971, 81.56)),
        (-12.531, d22, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 25
        (0.0, 0.53, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
