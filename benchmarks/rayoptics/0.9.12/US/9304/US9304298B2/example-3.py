"""US9304298B2/example-3: zoom lens, 9 elements, 3.82 to 18.35 mm, f/3.86 to 5.49. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d6, d10, d11, d16, d18
    1: (3.82, 3.86, 45.215, 0.5, 9.39, 5.84, 2.4, 1.45),
    2: (8.37, 4.91, None, 4.0, 5.89, 1.93, 3.59, 4.17),
    3: (18.35, 5.49, None, 8.99, 0.9, 0.9, 4.2, 4.59),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.79432e-04, -4.29538e-07, 1.90394e-08, -4.62468e-10),
    6: (0.0, 1.467586e-04, 1.73874e-07, 0.0, 0.0),
    7: (0.0, -1.45072e-04, -4.84437e-05, -2.95716e-08, 4.62249e-08),
    8: (0.0, -1.78443e-03, 2.94906e-05, -1.40099e-05, 2.0305e-09),
    9: (0.0, -9.30675e-04, 7.17812e-05, 8.73913e-07, -2.09447e-07),
    10: (0.0, -1.09602e-03, 3.04657e-05, -1.22498e-07, 0.0),
    12: (0.0, -4.30124e-04, 2.72025e-06, 0.0, 0.0),
    13: (0.0, 6.524e-04, -3.16143e-06, 3.85219e-07, 0.0),
    19: (0.0, 1.58687e-04, 7.76641e-06, -1.05484e-07, 0.0),
    20: (0.0, 1.20347e-03, -4.02664e-06, 1.03124e-07, 0.0),
}  # fmt: skip


def rows(d6, d10, d11, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 0.5, (2.001, 29.13)),  # 1
        (9.68, 1.97, None),
        (0.0, 8.1, (1.92286, 20.88)),
        (0.0, 0.15, None),
        (11.43, 2.83, (1.61881, 63.85)),  # 5
        (-11.133, d6, None),
        (-24.279, 0.5, (1.8537, 40.58)),
        (4.179, 1.26, None),
        (14.302, 1.78, (2.103, 18.05)),
        (4710.816, d10, None),  # 10
        (0.0, d11, None),  # 11: stop
        (6.409, 2.44, (1.61881, 63.85)),
        (-13.508, 2.39, None),
        (29.992, 0.4, (2.001, 29.13)),
        (4.349, 2.39, (1.48749, 70.23)),  # 15
        (-8.597, d16, None),
        (-20.612, 0.4, (1.7859, 44.2)),
        (7.299, d18, None),
        (11.03, 3.09, (1.53071, 55.69)),
        (-9.161, 2.0, None),  # 20
        (0.0, 0.8, (1.51633, 64.14)),
        (0.0, 0.94, None),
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
