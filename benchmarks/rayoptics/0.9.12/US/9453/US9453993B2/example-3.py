"""US9453993B2/example-3: zoom lens, 19 elements, 9.27 to 130.95 mm, f/4.11 to 5.71. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d13, d16, d28, d31
    1: (9.27001, 4.11, 42.66459, 2.1, 24.57776, 5.01075, 2.25, 1.15583, 14.049289),
    2: (17.98649, 5.12, None, 14.22823, 16.2784, 3.17327, 4.08748, 11.01481, 14.049174),
    3: (60.50024, 5.73, None, 35.96983, 5.38702, 4.36075, 2.9, 29.01229, 14.04909),
    4: (89.5004, 5.75, None, 41.57489, 3.71762, 3.46075, 3.8, 32.10086, 14.04903),
    5: (130.95047, 5.71, None, 45.70436, 2.2, 1.8, 5.46075, 34.42483, 14.049033),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-4.8195, 4.21558e-05, -2.17082e-07, -2.45102e-09, 5.51411e-11, -2.8595e-13),
    28: (0.0, -6.70317e-05, -2.8299e-07, 5.39592e-10, -1.47007e-11, 0.0),
    31: (0.0, 2.67692e-05, 2.52197e-08, -6.04092e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d13, d16, d28, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (142.4935, 1.635, (1.95, 29.37)),  # 1
        (42.2502, 8.5971, (1.49782, 82.57)),
        (-244.5599, 0.1, None),
        (43.528, 4.7901, (1.83481, 42.73)),
        (290.5464, d5, None),  # 5
        (500.0, 1.0, (1.85135, 40.1)),
        (9.0471, 4.3168, None),
        (-20.3544, 1.0, (1.90366, 31.27)),
        (42.4575, 0.7313, None),
        (28.0881, 4.0634, (1.80809, 22.74)),  # 10
        (-12.5975, 1.0, (1.883, 40.66)),
        (-38.6924, d12, None),
        (0.0, d13, None),  # 13: stop
        (31.6163, 1.0, (1.883, 40.66)),
        (15.7262, 3.3464, (1.59319, 67.9)),  # 15
        (-39.3012, d16, None),
        (13.5, 9.6782, (1.717, 47.98)),
        (-38.7323, 1.0, (1.883, 40.66)),
        (11.8099, 2.0, None),
        (19.9976, 3.2554, (1.5168, 63.88)),  # 20
        (-12.011, 1.0, (1.85026, 32.35)),
        (-20.9691, 1.5, None),
        (-39.8308, 1.0, (1.95, 29.37)),
        (10.4776, 3.5701, (1.6727, 32.19)),
        (-30.1182, 0.5349, None),  # 25
        (36.6513, 5.1773, (1.58144, 40.98)),
        (-8.5118, 1.0, (1.8208, 42.71)),
        (-28.2741, d28, None),
        (-40.0, 1.9141, (1.49782, 82.57)),
        (-18.1052, 1.0, (1.83441, 37.28)),  # 30
        (-22.6207, d31, None),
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
