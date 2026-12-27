"""US8243183B2/example-2: zoom lens, 11 elements, 5.07 to 23.87 mm, f/3.59 to 5.26. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d11, d12, d20, d22
    1: (5.07, 3.59, 40.005, 1.03, 8.83, 7.93, 2.79, 2.6),
    2: (11.7, 4.96, None, 6.38, 3.48, 4.91, 6.31, 2.1),
    3: (23.87, 5.26, None, 8.86, 1.0, 0.2, 10.92, 2.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (2.598, -9.55137e-05, -8.44263e-07, 2.97645e-08, -9.71553e-10),
    6: (0.306, 9.36195e-05, -7.48511e-07, 5.34226e-08, -1.13638e-09),
    7: (5.341, -4.72102e-04, 4.10116e-05, -5.18872e-07, -2.95827e-08),
    8: (-81.332, -7.36594e-05, -3.65771e-06, 2.00444e-06, -1.22556e-07),
    13: (-0.648, -4.89727e-05, 5.25452e-06, 4.40791e-07, 0.0),
    14: (0.366, 4.80353e-04, 7.90419e-07, 6.83897e-07, 0.0),
}  # fmt: skip


def rows(d6, d11, d12, d20, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (34.414, 0.6, (2.00069, 25.46)),  # 1
        (8.335, 2.79, None),
        (0.0, 8.2, (1.84666, 23.78)),
        (0.0, 0.2, None),
        (18.909, 2.69, (1.6779, 55.34)),  # 5
        (-12.048, d6, None),
        (-15.198, 0.48, (1.83481, 42.71)),
        (23.675, 0.31, None),
        (-1230.529, 1.38, (1.92286, 20.88)),
        (-10.449, 0.49, (1.883, 40.76)),  # 10
        (65.116, d11, None),
        (0.0, d12, None),  # 12: stop
        (7.235, 3.1, (1.51633, 64.14)),
        (-16.188, 0.1, None),
        (11.655, 3.18, (1.497, 81.54)),  # 15
        (-7.238, 0.5, (1.58144, 40.75)),
        (-16.61, 0.1, None),
        (15.002, 2.0, (1.76182, 26.52)),
        (-7.169, 0.48, (2.00069, 25.46)),
        (4.4, d20, None),  # 20
        (-88.231, 1.75, (1.51633, 64.14)),
        (-9.746, d22, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 25
        (0.0, 0.37, None),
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
