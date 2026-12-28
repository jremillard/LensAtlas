"""US10009524B2/example-5: zoom lens, 14 elements, 8.453 to 39.827 mm, f/1.77 to 2.91. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d2, d4, d10, d15, d21, d23, d25
    1: (8.4526, 1.7681, 41.9813, 1.7849, 15.8797, 1.5, 11.7447, 3.75, 10.2037, 1.125724),
    2: (18.3752, 2.76559, None, 15.2579, 6.2766, 3.2076, 5.2232, 13.1667, 12.4749, 1.119766),
    3: (39.8267, 2.91241, None, 31.4116, 3.0, 3.5305, 1.0275, 32.8507, 13.2947, 1.107009),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 6.97623e-05, -4.55558e-07, 2.0175e-09, -4.45169e-12, 3.94402e-15),
    4: (0.0, 9.83721e-06, 4.69214e-08, -5.16354e-09, 3.09018e-11, 0.0),
    10: (0.0, 9.59464e-05, 5.95879e-07, 1.04087e-08, 1.68609e-10, 0.0),
    11: (0.0, 6.27571e-05, 7.50518e-08, 9.79854e-09, 1.77743e-10, 0.0),
    16: (0.0, -9.03584e-05, 7.89697e-08, -2.33135e-09, 6.7195e-12, 0.0),
    17: (0.0, 5.78163e-05, -1.0601e-07, 8.73493e-10, 1.24235e-12, 0.0),
    22: (0.0, 8.74961e-07, -3.05392e-07, 2.57988e-09, -9.91658e-12, 0.0),
    23: (0.0, 1.97911e-05, -3.81015e-07, 3.46888e-09, -1.23442e-11, 0.0),
}  # fmt: skip


def rows(d2, d4, d10, d15, d21, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (72.2053, 3.1063, (1.59282, 68.6)),  # 1
        (-208.5292, d2, None),
        (-45.1576, 0.8625, (1.805, 41)),
        (16.2122, d4, None),
        (-62.3251, 0.375, (1.86908, 24.3)),  # 5
        (9.4828, 0.0075, (1.56732, 42.8)),
        (9.4828, 3.0146, (1.90366, 31.3)),
        (-28.1149, 0.375, None),
        (-44.2331, 0.375, (1.684, 31.3)),
        (-166.7442, d10, None),  # 10
        (-12.825, 0.375, (1.58332, 59.3)),
        (35.1573, 0.0075, (1.56732, 42.8)),
        (35.1573, 1.9206, (1.97908, 18.8)),
        (-35.3452, 0.3825, None),
        (0.0, d15, None),  # 15: stop
        (13.1983, 4.5, (1.497, 81.6)),
        (-18.7329, 0.075, None),
        (19.2472, 3.0535, (1.76681, 49.7)),
        (-31.9166, 0.0075, (1.56732, 42.8)),
        (-31.9166, 0.525, (1.80582, 25.6)),  # 20
        (10.3625, d21, None),
        (17.3872, 4.9385, (1.51776, 69.9)),
        (-317.3153, d23, None),
        (0.0, 0.825, (1.5168, 64.2)),
        (0.0, d25, None),  # 25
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
