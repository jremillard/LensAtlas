"""US9116335B2/example-6: zoom lens, 12 elements, 4.53 to 90.1 mm, f/3.1 to 7.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d19, d21, d24
    1: (4.53, 3.1, 36.36, 0.58, 16.89, 1.61, 2.14, 6.33),
    2: (17.67, 4.96, 12.37, 12.23, 5.54, 6.07, 6.31, 9.76),
    3: (90.1, 7.46, 2.46, 24.21, 0.1, 10.86, 15.43, 3.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.435075, -2.37954e-04, -5.85961e-06, -1.90896e-07, 1.43676e-08),
    11: (-31.4496, -3.74365e-04, -9.84448e-06, 2.76983e-07, -1.49358e-09),
    12: (-1.017, -4.14614e-04, -1.54346e-05, -1.09721e-06, 1.05705e-07),
    13: (-28.4295, -6.91609e-04, -2.55995e-05, 1.8576e-06, 4.19133e-08),
    17: (0.136129, 1.73512e-03, -2.95783e-05, 2.30519e-05, 4.91735e-07),
    18: (-3026.08, 1.05336e-03, 1.98544e-05, 1.00614e-05, 7.68646e-07),
}  # fmt: skip


def rows(d5, d11, d19, d21, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (35.064, 0.78, (1.84666, 23.9)),  # 1
        (23.171, 3.2, (1.497, 81.5)),
        (-185.48, 0.13, None),
        (32.338, 2.02, (1.713, 53.9)),
        (93.649, d5, None),  # 5
        (-143.439, 0.42, (1.804, 46.6)),
        (5.512, 2.88, None),
        (-24.674, 0.4, (1.72916, 54.7)),
        (10.754, 0.1, None),
        (9.284, 2.05, (1.6355, 23.9)),  # 10
        (-41.336, d11, None),
        (6.274, 1.47, (1.61405, 55)),
        (38.359, 0.73, None),
        (0.0, 0.72, None),  # 14: stop
        (6.383, 0.5, (1.6355, 23.9)),  # 15
        (3.896, 0.73, None),
        (7.827, 1.22, (1.497, 81.5)),
        (-95.885, 0.2, None),
        (0.0, d19, None),
        (113.86, 0.4, (1.883, 40.8)),  # 20
        (18.066, d21, None),
        (14.478, 2.54, (1.7725, 49.6)),
        (-39.691, 0.5, (1.92286, 18.9)),
        (-165.955, d24, None),
        (0.0, 1.0, (1.51633, 64.1)),  # 25
        (0.0, 1.2, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
