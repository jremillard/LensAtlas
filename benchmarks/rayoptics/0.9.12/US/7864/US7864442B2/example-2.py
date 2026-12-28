"""US7864442B2/example-2: zoom lens, 12 elements, 5.15 to 73.5 mm, f/3.59 to 5.6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d10, d17, d19, d25
    1: (5.15, 3.59, 38.4, 0.6, 32.658, 3.298, 3.702, 0.609329),
    2: (19.4, 4.8, 11.2, 15.033, 13.902, 5.219, 7.524, 0.621002),
    3: (73.5, 5.6, 3.0, 25.28, 0.867, 7.285, 8.846, 0.613067),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    18: (0.0, -1.21253e-03, 2.22342e-04, -4.02745e-05, 3.23933e-06, -6.79369e-08, 0.0),
    19: (0.0, -7.25511e-04, 1.79029e-04, -2.25504e-05, 3.6314e-07, 9.66694e-08, 0.0),
    20: (0.0, 4.86908e-04, 5.6134e-05, -1.98535e-06, 2.35391e-08, -1.35935e-10, 1.80769e-12),
    21: (0.0, 5.85782e-04, 2.83574e-05, 9.1634e-08, -8.40465e-09, -1.21404e-09, 3.31947e-11),
}  # fmt: skip


def rows(d5, d10, d17, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (68.546, 1.5, (1.84666, 23.8)),  # 1
        (31.546, 6.85, (1.48749, 70.4)),
        (-240.035, 0.2, None),
        (26.948, 3.33, (1.804, 46.6)),
        (73.546, d5, None),  # 5
        (73.546, 0.9, (1.83481, 42.7)),
        (8.155, 6.17, None),
        (-20.92, 0.8, (1.51742, 52.4)),
        (11.694, 2.31, (1.92286, 20.9)),
        (33.778, d10, None),  # 10
        (21.169, 1.37, (1.883, 40.8)),
        (-69.694, 0.2, None),
        (0.0, 0.05, None),  # 13: stop
        (11.835, 2.17, (1.51633, 64.2)),
        (-11.835, 3.05, (1.8044, 39.6)),  # 15
        (7.249, 2.74, (1.58913, 61.2)),
        (-13.002, d17, None),
        (25.791, 1.0, (1.607, 27)),
        (6.541, d19, None),
        (-27.641, 2.21, (1.525, 56)),  # 20
        (-7.588, 1.0, None),
        (0.0, 0.5, (1.5231, 54)),
        (0.0, 3.69, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, d25, None),  # 25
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
