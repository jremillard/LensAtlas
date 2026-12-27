"""US10809505B2/example-1: zoom lens, 8 elements, 3.53 to 12.35 mm, f/1.85 to 2.94. RayOptics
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
    1: (3.53, 1.85, 74.035, 24.98, 2.2, 3.6),
    2: (7.01, 2.29, None, 8.93, 5.48, 4.17),
    3: (12.35, 2.94, None, 1.51, 11.28, 3.87),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-0.073, -1.15189e-04, 1.85692e-07, -4.07128e-09),
    9: (0.0, 2.30009e-04, -4.84996e-07, 2.84944e-09),
    13: (0.0, -2.82008e-04, 2.32231e-05, 0.0),
    14: (0.0, -7.12837e-04, 2.19498e-05, 0.0),
    15: (0.0, -3.52012e-04, -2.50287e-05, 0.0),
    16: (0.0, 3.52271e-04, -4.65822e-06, 0.0),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (115.244, 1.2, (1.816, 46.62)),  # 1
        (9.05, 6.46, None),
        (-26.934, 1.0, (1.6516, 58.55)),
        (21.191, 1.5, None),
        (20.344, 2.5, (1.89286, 20.36)),  # 5
        (65.066, d6, None),
        (0.0, 0.5, None),  # 7: stop
        (8.865, 3.58, (1.7432, 49.34)),
        (-37.387, 0.97, None),
        (21.431, 0.8, (2.001, 29.13)),  # 10
        (6.094, 4.05, (1.43875, 94.66)),
        (-11.401, d12, None),
        (-39.154, 0.8, (1.53071, 55.69)),
        (14.001, d14, None),
        (15.009, 1.5, (1.53071, 55.69)),  # 15
        (-66.936, 1.5, None),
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
