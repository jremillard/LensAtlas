"""US9588324B2/example-12: zoom lens, 9 elements, 14.75 to 41.59 mm, f/3.6 to 5.8. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d17
    1: (14.75, 3.6, 40.515, 0.7, 12.99, 5.69, 2.58),
    2: (24.77, 4.8, None, 4.2, 8.06, 1.81, 13.92),
    3: (41.59, 5.8, None, 10.46, 0.7, 1.88, 23.18),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -2.69474e-05, 1.34978e-07, 0.0),
    9: (0.225, 1.34693e-04, 8.09853e-07, 0.0),
    14: (0.0, 9.07844e-05, 1.71338e-06, 0.0),
    15: (0.0, 1.53936e-04, -1.18712e-06, -2.23432e-09),
    16: (0.0, 8.2256e-06, -3.19814e-06, 0.0),
    17: (0.0, -1.39032e-04, 8.36251e-07, 0.0),
}  # fmt: skip


def rows(d3, d7, d13, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (57.828, 0.8, (1.85026, 32.27)),  # 1
        (40.397, 3.0, (1.497, 81.54)),
        (131.245, d3, None),
        (-1143.65, 1.0, (1.72903, 54.04)),
        (12.308, 4.13, None),  # 5
        (14.638, 2.28, (1.63493, 23.9)),
        (23.825, d7, None),
        (10.979, 3.35, (1.7432, 49.34)),
        (140.486, 1.0, None),
        (0.0, 1.0, None),  # 10: stop
        (36.575, 0.8, (1.90366, 31.32)),
        (7.739, 4.11, (1.497, 81.61)),
        (-11.792, d13, None),
        (-20.401, 2.58, (1.63493, 23.9)),
        (-11.697, 2.5, None),  # 15
        (-8.584, 1.0, (1.53071, 55.69)),
        (40.689, d17, None),
        (0.0, 3.0, (1.51633, 64.14)),
        (0.0, 1.0, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
