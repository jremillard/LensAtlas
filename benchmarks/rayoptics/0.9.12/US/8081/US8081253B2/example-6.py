"""US8081253B2/example-6: zoom lens, 6 elements, 4.61 to 16.14 mm, f/2.89 to 6.01. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d9, d13
    1: (4.61, 2.89, 40.12, 12.71, 2.3, 3.09),
    2: (7.29, 3.6, None, 6.91, 4.94, 3.08),
    3: (16.14, 6.01, None, 1.6, 13.95, 2.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 9.19304e-04, -1.59914e-05, -2.00653e-07, 7.26801e-09),
    2: (0.576, 4.20396e-04, 1.23717e-05, -1.88963e-06, -4.69727e-08),
    6: (-2.144, 8.73053e-04, -4.2815e-05, -1.50232e-05, -2.57889e-06),
    7: (0.0, -3.19558e-04, 5.83092e-05, -3.9748e-05, 0.0),
    13: (-6.15, -1.0491e-03, 4.05974e-05, -8.82329e-07, 0.0),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-101.96, 0.8, (1.8061, 40.92)),  # 1
        (6.026, 2.24, None),
        (7.927, 1.25, (1.92286, 18.9)),
        (11.714, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (4.32, 1.61, (1.58313, 59.38)),
        (-11.28, 0.1, None),
        (5.926, 1.5, (1.92286, 18.9)),
        (2.876, d9, None),
        (-10.0, 0.8, (1.497, 81.61)),  # 10
        (-11.321, 0.1, None),
        (-44.614, 1.56, (1.497, 81.61)),
        (-7.436, d13, None),
        (0.0, 0.5, (1.54771, 62.84)),
        (0.0, 0.5, None),  # 15
        (0.0, 0.5, (1.51633, 64.14)),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
