"""US8953251B2/example-6: zoom lens, 13 elements, 5.16 to 77.9 mm, f/3.21 to 5.77. RayOptics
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
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d11, d15, d24, d26, d28
    1: (5.16, 3.21, 33.18, 0.53, 5.36, 18.0, 3.13, 7.14, 4.88),
    2: (17.7, 4.31, 12.35, 9.29, 0.93, 6.54, 9.63, 8.31, 8.67),
    3: (77.9, 5.77, 2.85, 18.24, 0.74, 0.42, 12.59, 16.3, 3.83),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0819995, -7.55869e-05, -2.98397e-06, 1.29543e-07, -3.02166e-09),
    16: (0.230102, -1.98424e-04, 4.09245e-06, -2.01826e-07, -3.68361e-09),
    17: (0.0, -8.49659e-08, 7.51034e-06, -3.9767e-07, 0.0),
    21: (34.8251, 1.01068e-04, 5.65942e-06, -1.69562e-07, 5.90897e-09),
}  # fmt: skip


def rows(d5, d11, d15, d24, d26, d28):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (57.394, 0.88, (1.84666, 23.9)),  # 1
        (21.123, 4.38, (1.48749, 70.2)),
        (-254.232, 0.06, None),
        (22.89, 2.63, (1.883, 40.8)),
        (139.584, d5, None),  # 5
        (306.573, 0.81, (1.85135, 40.1)),
        (6.295, 3.63, None),
        (-11.818, 0.5, (1.883, 40.8)),
        (99.89, 0.19, None),
        (21.587, 1.88, (1.95906, 17.5)),  # 10
        (-34.889, d11, None),
        (0.0, 8.75, (1.834, 37.2)),
        (0.0, 1.25, None),
        (-26.724, 0.5, (1.48749, 70.2)),
        (-108.223, d15, None),  # 15
        (9.418, 2.38, (1.55332, 71.7)),
        (-50.324, 1.0, None),
        (0.0, 1.25, None),  # 18: stop
        (9.604, 0.63, (1.90366, 31.3)),
        (7.027, 1.88, None),  # 20
        (45.352, 3.63, (1.58313, 59.4)),
        (-5.602, 0.5, (1.834, 37.2)),
        (-12.961, 0.75, None),
        (0.0, d24, None),
        (-66.081, 0.5, (1.7725, 49.6)),  # 25
        (34.275, d26, None),
        (17.206, 2.63, (1.48749, 70.2)),
        (-27.674, d28, None),
        (0.0, 0.38, (1.51633, 64.1)),
        (0.0, 1.63, None),  # 30
        (0.0, 0.63, (1.51633, 64.1)),
        (0.0, 0.5, None),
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
