"""US8125561B2/example-2: zoom lens, 10 elements, 4.291 to 19.676 mm, f/3.67 to 5.66. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d7, d11, d14, d19, d21
    1: (4.29104, 3.6672, 37.33, 0.20025, 5.06826, 3.6468, 0.87034, 0.92227),
    2: (9.18774, 4.968, None, 2.50695, 2.76199, 1.72771, 1.00172, 2.70887),
    3: (19.6756, 5.6583, None, 5.17188, 0.1, 0.8, 0.71512, 3.92227),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-2.8669, 1.0237e-03, -3.8692e-06, 0.0),
    6: (-1.6136, 3.5721e-04, -3.5344e-06, 0.0),
    7: (-0.2595, 5.6024e-04, -2.3892e-06, 0.0),
    8: (4.1179, 1.1486e-03, -1.798e-04, 2.9249e-05),
    9: (-3.2055, 9.649e-03, -3.9387e-04, -1.5704e-04),
    10: (-2.7902, -1.1654e-03, 2.2599e-03, -2.7782e-04),
    11: (8.6884, -3.5925e-03, 6.0791e-04, 7.0546e-05),
    12: (-0.0187, -4.1281e-04, -1.204e-05, 0.0),
    15: (-0.8674, 1.2723e-03, 3.4361e-05, -9.3243e-06),
    16: (-1.3538, 1.4617e-04, -1.6684e-04, 2.9198e-06),
    19: (-10.0, 7.0989e-03, 7.4291e-04, 2.0211e-04),
    23: (-4.1125, -3.3921e-03, 5.9579e-05, 0.0),
}  # fmt: skip


def rows(d7, d11, d14, d19, d21):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 0.0, None),  # 1
        (86.1593, 0.6, (1.82918, 24.06)),
        (9.3401, 1.2513, None),
        (0.0, 6.0, (1.91048, 31.32)),
        (0.0, 0.2, None),  # 5
        (8.6947, 1.8017, (1.59412, 67.02)),
        (-8.4514, d7, None),
        (-7.949, 0.6, (1.74678, 49.34)),
        (2.4887, 0.2419, None),
        (3.0988, 0.9389, (1.63895, 23.27)),  # 10
        (12.0059, d11, None),
        (8.7468, 0.6483, (1.53296, 55.69)),
        (0.0, 0.2, None),
        (0.0, d14, None),  # 14: stop
        (3.486, 2.077, (1.53296, 55.69)),  # 15
        (-10.2026, 0.3228, None),
        (21.4092, 1.2904, (1.49846, 81.54)),
        (-3.7739, 2.2943, (1.82918, 24.06)),
        (-238.8563, d19, None),
        (-4.2982, 0.5, (1.83945, 42.71)),  # 20
        (10.1628, d21, None),
        (-321.3296, 2.0241, (1.53296, 55.69)),
        (-3.1786, 0.0, None),
        (0.0, 0.2, None),
        (0.0, 0.3, (1.51825, 64.14)),  # 25
        (0.0, 0.8, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
