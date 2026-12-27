"""US8212913B2/table-45: zoom lens, 11 elements, 4.753 to 82.545 mm, f/2.92 to 4.58. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d18, d21, d23
    1: (4.7535, 2.91632, 38.5729, 0.6, 30.4225, 7.1164, 5.6389, 0.881646),
    2: (33.0068, 3.40741, None, 25.7167, 3.7366, 5.2988, 12.0307, 0.877166),
    3: (82.5448, 4.58326, None, 31.984, 2.1, 20.8442, 3.4581, 0.902115),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 3.25902e-06, -4.4233e-07, 5.29636e-09, -4.31002e-11),
    16: (0.0, -2.27404e-04, -2.77685e-06, -1.35222e-07, 2.23934e-09),
    19: (0.0, -5.38557e-05, 2.04635e-06, -3.36452e-08, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (49.86175, 1.15, (2.2, 24)),  # 1
        (33.5848, 4.7749, (1.497, 81.6)),
        (-1440.30841, 0.15, None),
        (29.61518, 3.4468, (1.7574, 47.6)),
        (80.22125, d5, None),  # 5
        (25.61075, 0.7, (2, 40)),
        (8.56646, 4.2794, None),
        (-19.98111, 0.8, (2, 40)),
        (18.92597, 1.4494, None),
        (23.39905, 1.7393, (1.99537, 20.7)),  # 10
        (-57.02638, 0.3, None),
        (0.0, d12, None),
        (0.0, 1.2, None),  # 13: stop
        (8.66667, 1.862, (1.74753, 49.3)),
        (227.60274, 0.9886, None),  # 15
        (10.56566, 2.0707, (1.77152, 45.4)),
        (-10.79646, 0.611, (1.80912, 30.5)),
        (5.83639, d18, None),
        (12.75563, 2.5, (1.487, 70.4)),
        (-13.32082, 0.45, (1.847, 23.8)),  # 20
        (-20.84567, d21, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d23, None),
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
