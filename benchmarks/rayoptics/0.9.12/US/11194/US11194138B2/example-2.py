"""US11194138B2/example-2: zoom lens, 17 elements, 10.77 to 18 mm, f/2.56 to 2.83. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d14, d22, d30
    1: (10.77, 2.56, 87.01, 77.78, 7.25, 37.99),
    2: (18.0, 2.83, 48.57, 20.7, 11.21, 54.59),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, 4.5774e-07, 1.38703e-10, -3.92146e-13, 2.01577e-16, -1.03983e-19),
    22: (0.0, 7.01849e-06, 1.46613e-08, -6.99691e-11, 4.55025e-13, -8.2268e-16),
}  # fmt: skip


def rows(d14, d22, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (112.398, 3.5, (2.001, 29.1)),  # 1
        (33.121, 26.5, None),
        (-362.128, 2.1, (1.43875, 94.9)),
        (62.134, 12.98, None),
        (-63.115, 2.0, (1.497, 81.5)),  # 5
        (88.525, 15.24, (1.65412, 39.7)),
        (-54.312, 3.6, None),
        (-40.632, 2.2, (1.43875, 94.9)),
        (83.071, 3.01, None),
        (124.966, 15.23, (1.51823, 58.9)),  # 10
        (-45.291, 2.91, None),
        (-51.763, 1.8, (1.497, 81.5)),
        (90.976, 6.35, (1.53172, 48.8)),
        (3413.946, d14, None),
        (0.0, 2.0, None),  # 15: stop
        (32.361, 7.81, (1.6779, 55.3)),
        (-2327.857, 1.54, None),
        (-104.285, 1.75, (1.92286, 18.9)),
        (43.418, 6.02, (1.92286, 18.9)),
        (-104.665, 5.85, None),  # 20
        (138.822, 2.06, (1.883, 40.8)),
        (49.985, d22, None),
        (197.152, 1.4, (2.001, 29.1)),
        (61.397, 7.96, (1.43875, 94.7)),
        (-51.412, 0.8, None),  # 25
        (62.041, 11.01, (1.43875, 94.7)),
        (-23.264, 1.8, (1.804, 46.6)),
        (237.457, 3.58, None),
        (894.661, 10.8, (1.59349, 67)),
        (-30.773, d30, None),  # 30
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
