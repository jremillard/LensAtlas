"""US10809505B2/example-2: zoom lens, 8 elements, 3.43 to 12.01 mm, f/1.84 to 3.27. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14
    1: (3.43, 1.84, 65.985, 21.38, 2.4, 3.8),
    2: (6.42, 2.46, None, 9.93, 4.14, 8.01),
    3: (12.01, 3.27, None, 1.5, 11.69, 7.19),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 7.67638e-05, -2.50591e-06, 0.0),
    4: (-0.128, -2.48684e-04, -7.24288e-06, 0.0),
    5: (0.0, -9.65078e-06, -2.91069e-06, 0.0),
    6: (0.0, -6.27705e-05, -1.97747e-06, 0.0),
    8: (0.0, -4.20754e-05, 1.60369e-08, 0.0),
    9: (0.0, 1.38009e-04, -5.03704e-08, 0.0),
    13: (0.0, -1.15901e-03, 1.53246e-05, 0.0),
    14: (0.0, -1.06286e-03, 7.08004e-06, 0.0),
    15: (0.0, 3.753e-04, 7.09008e-10, 0.0),
    16: (0.0, 1.15059e-03, -9.39135e-06, 9.13311e-08),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (85.638, 1.4, (1.6516, 58.55)),  # 1
        (8.0, 6.88, None),
        (-40.057, 1.6, (1.53071, 55.69)),
        (8.0, 2.16, None),
        (23.822, 2.45, (1.63493, 23.89)),  # 5
        (-66.569, d6, None),
        (0.0, 0.5, None),  # 7: stop
        (9.546, 2.56, (1.854, 40.39)),
        (-598.662, 1.55, None),
        (17.341, 0.85, (2.00069, 25.46)),  # 10
        (5.756, 4.39, (1.4565, 90.27)),
        (-14.055, d12, None),
        (85.891, 0.85, (1.53071, 55.69)),
        (9.071, d14, None),
        (13.277, 2.86, (1.53071, 55.69)),  # 15
        (-13.247, 1.5, None),
        (0.0, 1.3, (1.51633, 64.14)),
        (0.0, 0.51, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.53, None),  # 20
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
