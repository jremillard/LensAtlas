"""US8339714B2/example-1: zoom lens, 13 elements, 12.24 to 59 mm, f/4.01 to 5.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d3, d10, d11, d17, d20
    1: (12.24, 4.01, 44.47, 0.8, 26.47, 20.11, 1.8, 2.17),
    2: (26.8, 4.86, None, 16.31, 10.96, 10.7, 4.15, 9.23),
    3: (59.0, 5.73, None, 26.27, 1.0, 1.0, 10.07, 13.01),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 4.8148e-05, -9.50101e-08, 3.10123e-09, -1.06248e-11),
    10: (0.0, 3.1786e-05, -5.95034e-08, 3.20925e-09, -1.28394e-11),
    12: (0.0, -2.14397e-05, 3.59448e-07, -7.60025e-09, 5.16822e-11),
    13: (0.0, 1.62633e-05, 4.03049e-07, -9.70801e-09, 6.87773e-11),
    17: (0.0, 6.31351e-05, 4.29315e-07, 1.99802e-10, 6.12862e-11),
    21: (0.0, 3.73857e-05, -2.93542e-07, 1.94813e-09, -1.45331e-11),
    22: (0.0, 3.31689e-05, -3.17518e-07, 1.80831e-09, -1.49415e-11),
}  # fmt: skip


def rows(d3, d10, d11, d17, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (56.912, 1.4, (1.84666, 23.78)),  # 1
        (45.147, 6.69, (1.72916, 54.68)),
        (283.392, d3, None),
        (111.625, 1.2, (1.83481, 42.71)),
        (13.602, 8.52, None),  # 5
        (-34.083, 1.1, (1.788, 47.37)),
        (28.705, 5.46, (1.84666, 23.78)),
        (-132.078, 0.1, None),
        (82.32, 2.98, (1.52542, 55.78)),
        (-127.407, d10, None),  # 10
        (0.0, d11, None),  # 11: stop
        (14.782, 4.64, (1.497, 81.54)),
        (-58.889, 0.1, None),
        (16.19, 4.52, (1.51633, 64.14)),
        (-71.73, 1.35, (1.883, 40.76)),  # 15
        (10.334, 4.77, (1.497, 81.54)),
        (-26.51, d17, None),
        (-589.551, 1.0, (1.804, 46.57)),
        (9.438, 2.06, (1.84666, 23.78)),
        (13.756, d20, None),  # 20
        (30.356, 3.9, (1.51633, 64.14)),
        (-70.714, 13.4, None),
        (0.0, 4.0, (1.51633, 64.14)),
        (0.0, 0.8, None),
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
