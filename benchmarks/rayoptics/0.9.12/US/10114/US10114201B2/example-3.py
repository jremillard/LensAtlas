"""US10114201B2/example-3: zoom lens, 12 elements, 4.3 to 23.267 mm, f/1.65 to 3.43. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d9, d18, d20, d22
    1: (4.2999, 1.64794, 63.3793, 32.3766, 2.4074, 2.5388, 5.671962),
    2: (10.2626, 2.36762, None, 9.1534, 7.6251, 5.5803, 5.672214),
    3: (23.2668, 3.42894, None, 0.3, 14.9632, 14.068, 5.672579),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -4.68506e-05, -5.30856e-07, 1.00791e-08, -1.81092e-10, 0.0),
    11: (0.0, 6.06698e-05, -5.064e-07, 8.66107e-09, -1.71593e-10, 0.0),
    19: (0.0, -1.21005e-03, 3.89149e-05, -8.79174e-07, 1.07204e-08, 0.0),
    20: (0.0, -1.73368e-03, 4.63773e-05, -1.41376e-06, 1.68668e-08, -3.4934e-19),
    21: (0.0, 3.73067e-05, -1.1715e-06, 1.02286e-07, -1.04772e-09, 0.0),
    22: (0.0, 1.0329e-04, -2.41103e-06, 1.38368e-07, -1.37983e-09, 0.0),
}  # fmt: skip


def rows(d9, d18, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (41.4874, 1.4, (1.7725, 49.6)),  # 1
        (13.9369, 4.5601, None),
        (33.7923, 0.8, (1.83481, 42.7)),
        (15.9554, 4.7964, None),
        (-57.8071, 0.85, (1.48749, 70.4)),  # 5
        (16.6315, 4.0064, (1.92286, 20.9)),
        (93.1813, 2.7943, None),
        (-20.1646, 0.75, (1.83481, 42.7)),
        (-39.3445, d9, None),
        (15.3887, 5.0, (1.55352, 71.4)),  # 10
        (-50.4481, 1.7026, None),
        (0.0, 0.7823, None),  # 12: stop
        (39.9639, 0.6, (1.83481, 42.7)),
        (12.5826, 5.8576, (1.497, 81.6)),
        (-15.9768, 0.2, None),  # 15
        (28.2268, 3.5387, (1.59282, 68.6)),
        (-17.7335, 0.5, (1.8061, 33.3)),
        (-1290.8997, d18, None),
        (19.3448, 1.4104, (1.684, 31.3)),
        (6.5077, d20, None),  # 20
        (22.7422, 3.0272, (1.81607, 24.1)),
        (-28.4604, d22, None),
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
