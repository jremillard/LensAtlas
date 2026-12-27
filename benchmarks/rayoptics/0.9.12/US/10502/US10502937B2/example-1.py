"""US10502937B2/example-1: zoom lens, 14 elements, 3.879 to 54.897 mm, f/1.62 to 3.27. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d19, d21, d28
    1: (3.879, 1.618, 46.05, 0.603, 44.183, 16.443, 1.8, 7.981, 3.50721),
    2: (13.893, 2.749, None, 22.474, 22.312, 1.397, 7.622, 17.205, 3.5075),
    3: (54.897, 3.267, None, 43.51, 1.276, 1.198, 19.144, 5.882, 3.506752),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 1.7482e-04, -2.4934e-06, 1.092e-08),
    9: (0.0, 6.8473e-05, -2.7581e-06, 1.4844e-08),
    13: (0.0, -8.7499e-06, 2.9691e-08, -9.9775e-10),
    14: (0.0, 8.0659e-06, 1.1496e-09, -9.9167e-10),
    20: (0.0, 2.2878e-05, -4.7492e-08, 0.0),
    21: (0.0, -4.7326e-06, -4.0833e-07, 0.0),
    22: (0.0, 8.8542e-06, 4.842e-08, -5.7167e-09),
    23: (0.0, 1.2194e-04, -3.1253e-07, -4.658e-09),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (64.888, 1.6, (1.92119, 23.96)),  # 1
        (33.816, 6.0, (1.6968, 55.53)),
        (93.839, 0.25, None),
        (50.074, 3.95, (1.90043, 37.37)),
        (182.722, d5, None),  # 5
        (129.581, 0.95, (1.734, 51.47)),
        (10.626, 6.85, None),
        (-24.505, 0.8, (1.8061, 40.92)),
        (18.035, 4.64, None),
        (66.156, 3.4, (1.92119, 23.96)),  # 10
        (-46.676, d11, None),
        (0.0, d12, None),  # 12: stop
        (23.155, 5.524, (1.8061, 40.92)),
        (-98.693, 3.934, None),
        (18.761, 3.2, (1.497, 81.54)),  # 15
        (-933.988, 1.0, (1.92119, 23.96)),
        (13.426, 1.0, None),
        (20.814, 3.9, (1.64, 60.08)),
        (-35.161, d19, None),
        (-29.981, 0.5, (1.59201, 67.02)),  # 20
        (16.255, d21, None),
        (14.288, 3.88, (1.58313, 59.38)),
        (-40.359, 1.0, None),
        (20.801, 1.0, (1.95375, 32.32)),
        (8.9, 6.031, (1.618, 63.4)),  # 25
        (-31.832, 1.0, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, d28, None),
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
