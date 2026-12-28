"""US8264780B2/table-5: zoom lens, 9 elements, 3.74 to 44.84 mm, f/3.1 to 7.4. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d16, d18, d22
    1: (3.74, 3.1, 42.4, 0.5, 10.046, 2.0, 2.425, 0.589723),
    2: (14.21, 5.0, 10.9, 10.704, 4.19, 8.395, 1.572, 0.58922),
    3: (44.84, 7.4, 3.5, 17.034, 0.526, 15.262, 2.0, 0.582559),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -1.47e-03, -1.167e-04, 1.338e-07, -9.258e-07),
    10: (0.0, -1.511e-03, -5.296e-05, -1.013e-05, 0.0),
    12: (-1.0, -1.005e-03, 1.015e-04, 3.102e-05, 0.0),
    13: (0.0, 6.637e-04, 8.106e-05, 3.4e-05, 0.0),
    17: (0.0, 1.173e-03, -9.534e-05, 7.747e-06, -4.776e-07),
    18: (0.0, 1.473e-03, -1.931e-04, 1.751e-05, -8.394e-07),
}  # fmt: skip


def rows(d4, d10, d16, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (15.901, 0.75, (1.92286, 20.9)),  # 1
        (12.867, 0.361, None),
        (14.232, 2.728, (1.59282, 68.6)),
        (-311.365, d4, None),
        (430.453, 0.55, (1.883, 40.8)),  # 5
        (4.71, 1.333, None),
        (270.476, 0.5, (1.7725, 49.6)),
        (7.306, 0.1, None),
        (5.818, 1.087, (2.00272, 19.3)),
        (13.828, d10, None),  # 10
        (0.0, 0.15, None),  # 11: stop
        (4.197, 1.191, (1.497, 81.6)),
        (-7.468, 0.1, None),
        (2.985, 0.96, (1.48749, 70.4)),
        (7.07, 0.587, (1.90366, 31.3)),  # 15
        (2.391, d16, None),
        (18.0, 1.33, (1.54358, 55.7)),
        (-24.256, d18, None),
        (0.0, 0.3, (1.5168, 64.2)),
        (0.0, 0.56, None),  # 20
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, d22, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
