"""US8953251B2/example-5: zoom lens, 12 elements, 5.16 to 68.01 mm, f/3.5 to 5.77. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d22, d24, d26
    1: (5.16, 3.5, 33.18, 0.52, 5.57, 17.86, 3.13, 8.86, 5.63),
    2: (11.56, 4.68, 18.53, 3.74, 4.04, 7.16, 13.83, 7.97, 6.51),
    3: (68.01, 5.77, 3.26, 17.8, 0.74, 2.05, 18.94, 10.84, 3.64),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.075215, -3.93686e-05, 8.95884e-06, -6.16794e-07, 2.30798e-08),
    15: (0.0862579, -2.06264e-04, -2.03365e-06, -2.51572e-07, 1.20108e-10),
    16: (0.0, -5.65666e-05, 1.02907e-06, -6.23153e-07, 1.47642e-08),
    19: (0.0, 2.26845e-04, 1.29837e-05, -6.9495e-07, 4.57693e-08),
}  # fmt: skip


def rows(d5, d11, d13, d22, d24, d26):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (37.309, 0.88, (1.84666, 23.9)),  # 1
        (20.147, 4.38, (1.48749, 70.2)),
        (380.756, 0.06, None),
        (21.774, 2.63, (1.7725, 49.6)),
        (113.71, d5, None),  # 5
        (127.756, 0.88, (1.85135, 40.1)),
        (5.971, 3.25, None),
        (-14.727, 0.5, (1.883, 40.8)),
        (18.733, 0.19, None),
        (13.172, 1.88, (1.95906, 17.5)),  # 10
        (-127.366, d11, None),
        (0.0, 8.13, (1.834, 37.2)),
        (0.0, d13, None),
        (0.0, 0.13, None),  # 14: stop
        (8.21, 2.38, (1.76802, 49.2)),  # 15
        (155.976, 0.19, None),
        (10.276, 0.63, (1.90366, 31.3)),
        (6.106, 1.75, None),
        (-210.706, 3.25, (1.58313, 59.4)),
        (-4.782, 0.5, (1.834, 37.2)),  # 20
        (-10.679, 0.75, None),
        (0.0, d22, None),
        (-51.132, 0.5, (1.883, 40.8)),
        (-624.457, d24, None),
        (16.874, 2.63, (1.48749, 70.2)),  # 25
        (-34.455, d26, None),
        (0.0, 0.38, (1.51633, 64.1)),
        (0.0, 1.63, None),
        (0.0, 0.63, (1.51633, 64.1)),
        (0.0, 0.5, None),  # 30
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
