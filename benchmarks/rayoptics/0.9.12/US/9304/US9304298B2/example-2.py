"""US9304298B2/example-2: zoom lens, 10 elements, 3.91 to 18.8 mm, f/4.03 to 5.43. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d13, d18, d20
    1: (3.91, 4.03, 44.675, 0.5, 10.33, 5.13, 1.51, 1.64),
    2: (8.54, 5.08, None, 4.44, 6.39, 1.62, 2.7, 3.96),
    3: (18.8, 5.43, None, 9.93, 0.9, 0.9, 3.26, 4.12),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.89595e-04, 1.80336e-06, -6.11145e-08, 5.37248e-10),
    6: (0.0, 8.72575e-05, 2.26896e-06, -7.32667e-08, 8.18844e-10),
    7: (0.0, 1.12197e-03, -5.10784e-05, -2.79168e-06, 1.16978e-07),
    8: (0.0, -2.58679e-04, 8.28937e-05, 7.25167e-06, -1.50418e-06),
    11: (0.0, -1.50684e-03, 3.27739e-05, 2.14545e-05, -7.98449e-07),
    12: (0.0, -1.00574e-03, -2.22312e-05, 1.39239e-05, 0.0),
    14: (0.0, -5.89917e-04, -7.2415e-06, 0.0, 0.0),
    15: (0.0, 3.19972e-04, -7.84875e-06, 2.86898e-07, 0.0),
    18: (0.0, -1.3306e-04, 7.9701e-06, -5.84876e-06, 0.0),
    21: (0.0, 5.82829e-04, 0.0, 0.0, 0.0),
    22: (0.0, 1.6596e-03, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d13, d18, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (6181.608, 0.5, (2.001, 29.13)),  # 1
        (9.966, 2.15, None),
        (0.0, 8.1, (1.92286, 20.88)),
        (0.0, 0.15, None),
        (12.086, 2.84, (1.61881, 63.85)),  # 5
        (-11.596, d6, None),
        (-15.573, 0.49, (1.7432, 49.29)),
        (5.199, 1.1, None),
        (-75.708, 0.5, (1.6968, 55.53)),
        (19.492, 0.2, None),  # 10
        (9.192, 1.19, (1.82115, 24.06)),
        (296.829, d12, None),
        (0.0, d13, None),  # 13: stop
        (6.476, 2.6, (1.61881, 63.85)),
        (-13.494, 2.36, None),  # 15
        (10.901, 0.4, (2.001, 29.13)),
        (3.587, 2.77, (1.4971, 81.56)),
        (-44.262, d18, None),
        (-27.23, 0.4, (1.7859, 44.2)),
        (7.207, d20, None),  # 20
        (16.474, 2.98, (1.53071, 55.69)),
        (-7.572, 2.18, None),
        (0.0, 0.8, (1.51633, 64.14)),
        (0.0, 0.94, None),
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
