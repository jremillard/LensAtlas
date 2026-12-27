"""US8503093B2/example-8: zoom lens, 6 elements, 3.63 to 17.11 mm, f/2.75 to 7.05. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d14
    1: (3.63, 2.75, 43.28, 10.163, 2.602, 0.762873),
    2: (7.88, 4.1, None, 3.389, 6.726, 0.761897),
    3: (17.11, 7.05, None, 0.269, 15.678, 0.75821),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (4.402, -5.0579e-04, -1.3041e-04, 7.0122e-06, 1.304e-09),
    4: (0.0, -9.5363e-04, -8.6402e-05, 5.5133e-06, 5.3923e-08),
    6: (-0.757, -8.6187e-04, 0.0, 0.0, 0.0),
    7: (-3.5, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 1.0246e-03, -4.4886e-05, 1.3988e-06, 0.0),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1000.0, 0.7, (1.755, 52.3)),  # 1
        (4.1278, 1.3, None),
        (9.0001, 1.65, (1.6215, 24.9)),
        (38.3933, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (4.3229, 1.4, (1.49589, 82.2)),
        (-8.4553, 0.1, None),
        (3.8877, 1.25, (1.816, 45.6)),
        (27.1204, 0.4, (1.85026, 32.4)),
        (2.3579, d10, None),  # 10
        (-78.9226, 1.6, (1.5311, 56)),
        (-7.2924, 1.706, None),
        (0.0, 0.71, (1.5168, 64.1)),
        (0.0, d14, None),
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
