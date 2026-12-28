"""US8351128B2/example-1: zoom lens, 6 elements, 5.19 to 16.51 mm, f/2.88 to 5.29. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d11
    1: (5.19, 2.88, 33.21, 13.24, 5.34),
    2: (12.73, 4.47, 16.92, 3.17, 12.79),
    3: (20.28, 6.1, 10.82, 0.59, 20.23),
    4: (8.96, 3.67, 21.33, 6.09, 9.06),
    5: (16.51, 5.29, 13.21, 1.58, 16.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-62.5496, -3.2633e-04, 1.21318e-05, -1.15618e-07, 2.90934e-10),
    2: (-2.98511, 1.55377e-03, -1.45275e-05, 4.52973e-07, 1.66565e-08),
    6: (-0.899768, 1.19553e-03, 1.35242e-05, 4.22012e-06, -1.90053e-07),
}  # fmt: skip


def rows(d4, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (18.709, 1.1, (1.84954, 40.1)),  # 1
        (4.538, 1.77, None),
        (7.172, 1.9, (1.92286, 18.9)),
        (10.392, d4, None),
        (0.0, -0.3, None),  # 5: stop
        (4.015, 1.7, (1.84954, 40.1)),
        (14.802, 0.5, (1.80809, 22.8)),
        (3.345, 0.68, None),
        (9.704, 1.05, (1.7725, 49.6)),
        (-25.626, 0.1, None),  # 10
        (0.0, d11, None),
        (36.473, 1.4, (1.60311, 60.6)),
        (-24.994, 2.97, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, 0.5, None),  # 15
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 13, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[12:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
