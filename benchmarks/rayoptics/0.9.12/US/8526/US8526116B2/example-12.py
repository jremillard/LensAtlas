"""US8526116B2/example-12: zoom lens, 13 elements, 5.06 to 48.6 mm, f/3.88 to 7.11. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d8, d14, d15, d21, d24
    1: (5.06, 3.88, 40.355, 0.4, 13.44, 10.73, 3.11, 1.44),
    2: (14.0, 5.22, None, 6.31, 7.53, 5.32, 4.9, 5.05),
    3: (48.6, 7.11, None, 13.34, 0.5, 0.5, 8.75, 6.02),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -5.51597e-05, -5.93424e-07, -3.06482e-08, -2.95236e-10, 1.55158e-12),
    6: (0.0, -4.67636e-05, -1.85116e-06, 4.20573e-08, -7.69147e-10, 3.11932e-12),
    7: (0.0, -4.21268e-05, -6.90827e-06, 4.93793e-08, 6.78499e-10, 0.0),
    8: (0.0, -6.67998e-06, -7.06231e-06, 3.55063e-08, 4.25469e-10, 0.0),
    9: (0.0, -5.25607e-04, 3.92657e-05, -1.66551e-06, 2.85514e-08, 1.64766e-10),
    10: (0.0, -6.21457e-04, 4.26694e-05, -1.97602e-06, 5.57693e-08, 0.0),
    16: (0.0, -7.98458e-05, -6.1473e-07, 1.15974e-07, 6.44765e-09, 0.0),
    17: (0.0, 1.97018e-04, -5.03979e-06, 3.91512e-07, -6.94698e-09, 0.0),
    25: (0.0, 1.58864e-03, -1.45221e-05, -4.61592e-07, -1.02889e-08, 0.0),
    26: (0.0, 2.32294e-03, -5.35811e-05, 8.70541e-07, -3.15216e-08, 0.0),
}  # fmt: skip


def rows(d8, d14, d15, d21, d24):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-98.334, 0.5, (1.91082, 35.25)),  # 1
        (20.48, 1.95, None),
        (0.0, 13.0, (2.001, 29.14)),
        (0.0, 0.2, None),
        (21.44, 2.66, (1.4971, 81.56)),  # 5
        (-18.761, 0.2, None),
        (25.828, 1.41, (1.55332, 71.68)),
        (1323.081, d8, None),
        (-65.082, 0.4, (1.85135, 40.1)),
        (7.926, 1.65, None),  # 10
        (-9.658, 0.4, (1.59282, 68.63)),
        (58.866, 0.2, None),
        (24.456, 1.3, (1.92286, 20.88)),
        (-33.938, d14, None),
        (0.0, d15, None),  # 15: stop
        (6.078, 3.2, (1.58313, 59.38)),
        (-31.937, 0.2, None),
        (9.376, 2.31, (1.59551, 39.24)),
        (-5.557, 0.4, (1.91082, 35.25)),
        (4.348, 2.3, (1.497, 81.54)),  # 20
        (-13.641, d21, None),
        (17.973, 1.64, (1.69895, 30.13)),
        (-5.616, 0.4, (1.883, 40.76)),
        (5.645, d24, None),
        (353.417, 2.4, (1.4971, 81.56)),  # 25
        (-6.966, 2.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),  # 30
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
