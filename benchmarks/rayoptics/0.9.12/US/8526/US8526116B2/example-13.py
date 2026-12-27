"""US8526116B2/example-13: zoom lens, 13 elements, 5.05 to 48.53 mm, f/3.91 to 6.97. RayOptics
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
    1: (5.05, 3.91, 38.77, 0.37, 13.63, 10.75, 3.83, 1.54),
    2: (14.0, 6.47, None, 6.23, 7.76, 5.15, 5.69, 5.29),
    3: (48.53, 6.97, None, 13.48, 0.51, 0.48, 9.49, 6.17),
}

ASPHERES = {  # surface: K, A4, A6
    5: (0.0, -7.58837e-05, 5.45123e-07),
    6: (0.0, -1.45073e-04, 1.10767e-06),
    7: (0.0, 1.0682e-04, 2.03182e-07),
    8: (0.0, 2.21363e-04, -1.17891e-06),
    9: (0.0, -2.96088e-07, -3.87783e-06),
    10: (0.0, 3.13895e-05, -2.04445e-06),
    16: (0.0, -1.04239e-04, 1.5984e-09),
    17: (0.0, 1.44491e-04, -1.3916e-06),
    25: (0.0, 2.62391e-04, 6.7703e-06),
    26: (0.0, 3.63658e-04, 6.11788e-06),
}  # fmt: skip


def rows(d8, d14, d15, d21, d24):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-137.977, 0.5, (1.91082, 35.25)),  # 1
        (18.296, 1.47, None),
        (0.0, 13.0, (2.001, 29.14)),
        (0.0, 0.2, None),
        (27.83, 2.42, (1.4971, 81.56)),  # 5
        (-21.781, 0.2, None),
        (17.646, 1.6, (1.55332, 71.68)),
        (5385.641, d8, None),
        (-81.876, 0.41, (1.85135, 40.1)),
        (8.178, 1.62, None),  # 10
        (-8.966, 0.43, (1.59282, 68.63)),
        (60.035, 0.2, None),
        (22.584, 1.56, (1.92286, 20.88)),
        (-38.516, d14, None),
        (0.0, d15, None),  # 15: stop
        (6.5, 2.97, (1.58313, 59.38)),
        (-35.016, 0.2, None),
        (9.201, 2.44, (1.59551, 39.24)),
        (-6.978, 0.4, (1.91082, 35.25)),
        (4.312, 1.86, (1.497, 81.54)),  # 20
        (-14.893, d21, None),
        (21.967, 1.45, (1.69895, 30.13)),
        (-5.828, 0.43, (1.883, 40.76)),
        (5.997, d24, None),
        (23.736, 2.41, (1.4971, 81.56)),  # 25
        (-9.274, 2.37, None),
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
