"""US10234663B2/example-1: zoom lens, 19 elements, 9.27 to 130.95 mm, f/4.12 to 5.77. RayOptics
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
    1: (9.27, 4.12, 42.66043, 2.1, 24.15923, 4.86826, 2.25, 1.5, 13.939373),
    2: (60.49999, 5.77, None, 36.64491, 5.26241, 4.21826, 2.9, 29.01348, 14.901613),
    3: (130.94999, 5.77, None, 46.82787, 2.2, 1.8, 5.31826, 34.90774, 14.938995),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (10.0, 3.74799e-05, -8.44116e-08, -3.25426e-09, 4.01677e-11, -1.7526e-13),
    28: (0.0, -7.5215e-05, -3.56328e-07, 1.74159e-09, -3.33007e-11, 0.0),
    31: (0.0, 2.74991e-05, -2.52954e-09, -1.90467e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d13, d16, d28, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (135.6506, 1.635, (1.95, 29.37)),  # 1
        (41.9822, 8.2991, (1.49782, 82.57)),
        (-344.6351, 0.1, None),
        (45.0112, 4.7994, (1.83481, 42.73)),
        (373.7571, d5, None),  # 5
        (345.5995, 1.0, (1.851348, 40.1)),
        (9.1082, 4.2862, None),
        (-21.4543, 1.0, (1.90366, 31.27)),
        (38.9573, 0.742, None),
        (26.9213, 4.0891, (1.80809, 22.74)),  # 10
        (-12.612, 1.0, (1.883, 40.66)),
        (-42.4301, d12, None),
        (0.0, d13, None),  # 13: stop
        (29.6793, 1.0, (1.883, 40.66)),
        (15.0612, 3.3397, (1.59319, 67.9)),  # 15
        (-42.4934, d16, None),
        (12.5743, 8.9691, (1.717, 47.97)),
        (-33.1381, 1.0, (1.883, 40.66)),
        (10.7605, 2.0, None),
        (19.2566, 3.2971, (1.5168, 63.88)),  # 20
        (-11.7331, 1.0, (1.85026, 32.35)),
        (-20.857, 1.5, None),
        (-40.3315, 1.0, (1.95, 29.37)),
        (11.6425, 3.485, (1.6727, 32.18)),
        (-26.8269, 0.1735, None),  # 25
        (33.9424, 5.2543, (1.58144, 40.98)),
        (-8.0332, 1.0, (1.820798, 42.71)),
        (-31.119, d28, None),
        (-40.0, 2.0872, (1.49782, 82.57)),
        (-16.7056, 1.0, (1.83441, 37.28)),  # 30
        (-21.8116, d31, None),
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
