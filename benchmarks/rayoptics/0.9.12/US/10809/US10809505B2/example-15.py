"""US10809505B2/example-15: zoom lens, 8 elements, 3.43 to 10.29 mm, f/2.99 to 4.79. RayOptics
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
    1: (3.43, 2.99, 64.555, 20.76, 2.4, 3.8),
    2: (5.94, 3.6, None, 9.53, 3.11, 6.26),
    3: (10.29, 4.79, None, 3.59, 3.77, 11.49),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 2.62745e-05, -2.50727e-06, 2.372e-07),
    11: (0.0, -5.05801e-04, 1.02059e-05, 0.0),
    12: (0.0, 3.95717e-04, 7.87815e-06, 0.0),
    13: (0.0, 5.42881e-04, -2.7497e-05, 0.0),
    14: (0.0, 2.56966e-04, -3.90543e-05, 0.0),
    15: (0.0, -9.42772e-04, 2.13813e-05, 0.0),
    16: (0.0, 1.59189e-04, 2.15085e-05, 0.0),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (36.065, 1.2, (1.72916, 54.68)),  # 1
        (10.081, 7.38, None),
        (-41.358, 1.0, (1.64, 60.08)),
        (9.717, 2.05, None),
        (11.199, 3.0, (1.92286, 18.9)),  # 5
        (16.774, d6, None),
        (0.0, 0.5, None),  # 7: stop
        (7.438, 5.03, (1.497, 81.61)),
        (-7.411, 0.8, (1.90366, 31.32)),
        (196.66, 0.5, None),  # 10
        (10.004, 1.67, (1.7432, 49.34)),
        (-10.77, d12, None),
        (-21.947, 0.8, (1.53071, 55.69)),
        (5.403, d14, None),
        (71.97, 2.76, (1.53071, 55.69)),  # 15
        (-6.898, 1.5, None),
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
