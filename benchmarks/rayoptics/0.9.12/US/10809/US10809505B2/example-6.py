"""US10809505B2/example-6: zoom lens, 8 elements, 3.43 to 13.72 mm, f/2.84 to 4.54. RayOptics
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
    1: (3.43, 2.84, 58.53, 24.27, 2.45, 3.8),
    2: (6.86, 3.72, None, 11.3, 3.25, 10.78),
    3: (13.72, 4.54, None, 1.5, 8.8, 12.95),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 4.56048e-04, -5.44367e-06, 1.69494e-08),
    4: (-4.84, 7.37515e-04, -7.59233e-06, 0.0),
    5: (0.0, -1.80249e-04, -2.13372e-06, 2.16895e-08),
    6: (0.0, -9.89379e-05, -3.96257e-06, 3.46357e-08),
    8: (0.0, -7.4492e-05, -1.94917e-07, 0.0),
    9: (0.0, 1.11034e-04, -5.22796e-08, 0.0),
    13: (0.0, -3.89309e-04, 3.21633e-05, 0.0),
    14: (0.0, -2.64558e-04, 2.72722e-05, 0.0),
    15: (0.0, 3.35144e-04, 1.62953e-06, 0.0),
    16: (0.0, 1.24088e-03, -1.27103e-05, 0.0),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (46.34, 1.4, (1.713, 53.87)),  # 1
        (10.0, 6.17, None),
        (-19.848, 1.6, (1.53071, 55.69)),
        (8.7, 3.8, None),
        (25.37, 2.35, (1.63493, 23.89)),  # 5
        (-89.673, d6, None),
        (0.0, 0.5, None),  # 7: stop
        (8.834, 2.13, (1.88202, 37.22)),
        (20622.747, 1.65, None),
        (23.06, 0.85, (2.00069, 25.46)),  # 10
        (5.25, 2.92, (1.497, 81.61)),
        (-15.362, d12, None),
        (73.314, 0.85, (1.53071, 55.69)),
        (7.92, d14, None),
        (11.114, 3.39, (1.53071, 55.69)),  # 15
        (-14.804, 1.5, None),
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
