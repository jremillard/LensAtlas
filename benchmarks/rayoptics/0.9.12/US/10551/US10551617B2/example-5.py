"""US10551617B2/example-5: zoom lens, 5 elements, 5 to 14.81 mm, f/3.31 to 5.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
IMAGE_RADIUS = -65.361
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d9
    1: (5.0, 3.31, 41.42, 13.24, 5.11),
    2: (10.01, 4.45, 21.325, 4.39, 8.95),
    3: (14.81, 5.54, 14.43, 1.51, 12.74),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.054, 6.55457e-04, 6.58358e-06, -2.46289e-07, 2.78647e-09),
    6: (-0.046, -8.80173e-05, -5.5879e-05, 1.71697e-05, -1.02603e-07),
    7: (25.043, -1.65043e-02, 5.74313e-03, -1.335e-03, 1.03147e-04),
    8: (-20.0, 2.70164e-04, -1.54152e-02, 2.73175e-03, -1.67175e-04),
    9: (0.0, 4.26655e-04, -1.52933e-04, 3.30331e-05, -1.04529e-06),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 11: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (280.642, 1.1, (1.80625, 40.91)),  # 1
        (4.524, 1.42, None),
        (7.69, 3.73, (2.00069, 25.46)),
        (15.841, d4, None),
        (0.0, -0.5, None),  # 5: stop
        (3.744, 4.0, (1.497, 81.54)),
        (-10.813, 0.5, (1.63387, 23.38)),
        (-12.855, 4.0, (1.68948, 31.02)),
        (400.588, d9, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 10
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
    sm.ifcs[-1].profile_cv = 1 / IMAGE_RADIUS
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 9, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[8:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
