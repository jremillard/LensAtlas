"""US10295802B2/example-6: zoom lens, 13 elements, 3.88 to 54.911 mm, f/1.53 to 3.62. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d17, d19, d26
    1: (3.88, 1.535, 47.1, 0.652, 39.284, 24.209, 1.8, 3.3, 3.502108),
    2: (13.9, 2.448, None, 21.73, 18.206, 8.359, 6.158, 14.792, 3.503722),
    3: (54.911, 3.615, None, 38.666, 1.27, 1.2, 18.49, 9.619, 3.504938),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 2.4982e-04, -6.3097e-06, 7.4826e-08, -4.8887e-10, 1.309e-12),
    9: (0.0, 1.1296e-04, -6.5158e-06, 7.8796e-08, -5.1308e-10, 1.3875e-12),
    13: (0.0, -1.3869e-05, 3.6314e-08, -1.0447e-09, 1.2984e-11, -1.9446e-13),
    14: (0.0, 1.5375e-05, -1.8471e-08, 7.7633e-10, -1.957e-11, -4.4054e-14),
    18: (0.0, 3.8084e-04, -1.1061e-05, 1.5509e-07, -5.1645e-10, -8.3679e-12),
    19: (0.0, 3.7263e-04, -1.0803e-05, 4.6473e-08, 2.7164e-09, -4.6246e-11),
    20: (0.0, -8.0337e-06, -9.6749e-07, -3.495e-08, 1.1473e-09, -1.674e-11),
    21: (0.0, 2.2738e-04, -4.8854e-06, 8.1344e-08, -1.0966e-09, 8.6599e-13),
}  # fmt: skip


def rows(d5, d11, d12, d17, d19, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (172.259, 1.4, (1.8, 29.84)),  # 1
        (34.197, 8.7, (1.497, 81.54)),
        (1460.498, 0.142, None),
        (44.219, 5.35, (1.883, 40.76)),
        (512.943, d5, None),  # 5
        (2423.461, 0.8, (1.755, 52.32)),
        (10.943, 6.466, None),
        (-60.609, 0.8, (1.85135, 40.1)),
        (15.318, 3.626, None),
        (46.981, 2.85, (2.00069, 25.46)),  # 10
        (-60.777, d11, None),
        (0.0, d12, None),  # 12: stop
        (17.473, 4.255, (1.8061, 40.88)),
        (5183.259, 4.168, None),
        (24.073, 1.156, (1.85478, 24.8)),  # 15
        (9.05, 5.689, (1.497, 81.54)),
        (-38.695, d17, None),
        (-39.794, 1.38, (1.51633, 64.14)),
        (10.215, d19, None),
        (10.888, 5.0, (1.59201, 67.02)),  # 20
        (-34.693, 0.7, None),
        (84.518, 0.679, (1.91082, 35.25)),
        (8.6, 5.937, (1.59282, 68.63)),
        (-17.0, 1.223, None),
        (0.0, 0.3, (1.51633, 64.14)),  # 25
        (0.0, d26, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
