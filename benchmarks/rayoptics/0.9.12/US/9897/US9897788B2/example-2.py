"""US9897788B2/example-2: zoom lens, 11 elements, 14.4 to 14.95 mm, f/4.11 to 3.54. RayOptics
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
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d2, d4, d8, d10, d16, d22
    1: (14.4, 4.11, 56.35, 11.7, 13.58, 1.0, 28.11, 4.4, 38.0),
    2: (17.0, 4.12, 51.84, 11.7, 13.58, 1.0, 17.23, 5.34, 41.36),
    3: (23.3, 4.12, 42.88, 11.7, 13.58, 1.0, 0.5, 7.45, 49.74),
    4: (14.95, 3.54, 55.36, 20.7, 4.58, 2.4, 26.71, 4.4, 38.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (-0.688974, -2.50316e-06, -7.2342e-09, 3.38423e-11, -8.47767e-14, 1.04407e-16, -5.30401e-20),
    6: (-0.426124, 6.08577e-06, -2.21942e-09, -1.22356e-10, 6.52737e-13, -1.51921e-15, 0.0),
    22: (0.0, 6.2859e-05, 2.0336e-08, 1.09045e-08, -2.43925e-10, 2.3377e-12, 0.0),
}  # fmt: skip


def rows(d2, d4, d8, d10, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (54.221, 3.0, (1.883, 40.8)),  # 1
        (30.036, d2, None),
        (39.029, 3.0, (1.7725, 49.6)),
        (22.163, d4, None),
        (31.408, 2.0, (1.497, 81.5)),  # 5
        (15.811, 17.67, None),
        (-43.849, 1.5, (1.53775, 74.7)),
        (-291.121, d8, None),
        (63.361, 4.42, (1.7495, 35.3)),
        (-181.295, d10, None),  # 10
        (0.0, 0.0, None),
        (19.945, 1.0, (1.85478, 24.8)),
        (15.824, 4.86, (1.57501, 41.5)),
        (-45.2, 1.63, None),
        (-30.862, 1.0, (1.62052, 58.4)),  # 15
        (66.542, d16, None),
        (0.0, 3.21, None),  # 17: stop
        (15.825, 5.13, (1.497, 81.5)),
        (-32.628, 0.3, None),
        (-70.502, 0.8, (1.91082, 35.3)),  # 20
        (14.573, 3.38, (1.58313, 59.4)),
        (-89.327, d22, None),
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
