"""US10809505B2/example-10: zoom lens, 8 elements, 3.43 to 10.29 mm, f/2.86 to 4.4. RayOptics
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
    1: (3.43, 2.86, 58.21, 22.4, 2.4, 4.49),
    2: (5.94, 3.46, None, 9.5, 5.49, 4.89),
    3: (10.29, 4.4, None, 1.51, 11.89, 3.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.01689e-04, -2.08978e-06, 9.67597e-09, 0.0),
    4: (0.0, -2.30002e-04, -1.17596e-06, -3.62207e-08, 4.17707e-11),
    8: (0.0, -1.25673e-04, 1.12861e-06, 0.0, 0.0),
    9: (0.0, 1.85728e-04, 7.96554e-07, 0.0, 0.0),
    13: (0.0, 3.58699e-04, 3.62811e-06, 0.0, 0.0),
    14: (0.0, 1.83054e-04, 2.3246e-06, 0.0, 0.0),
    15: (0.0, -9.59014e-05, 2.81248e-06, 0.0, 0.0),
    16: (0.0, 1.00937e-03, 2.69905e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (37.733, 1.4, (1.72916, 54.68)),  # 1
        (10.0, 6.61, None),
        (-17.996, 1.4, (1.51633, 64.14)),
        (8.718, 3.53, None),
        (27.935, 2.35, (1.92119, 23.96)),  # 5
        (-2989.658, d6, None),
        (0.0, 0.5, None),  # 7: stop
        (7.813, 1.72, (1.7432, 49.34)),
        (-47.682, 1.83, None),
        (106.097, 0.85, (1.90366, 31.32)),  # 10
        (5.099, 2.18, (1.497, 81.61)),
        (-12.959, d12, None),
        (-26.321, 0.85, (1.53071, 55.69)),
        (15.51, d14, None),
        (7.059, 3.12, (1.53071, 55.69)),  # 15
        (-35.043, 1.5, None),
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
