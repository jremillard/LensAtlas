"""US8199412B2/example-1: zoom lens, 11 elements, 5.13 to 24.42 mm, f/4 to 5.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d7, d12, d13, d21, d23
    1: (5.13, 4.0, 37.65, 1.05, 7.5, 9.01, 2.4, 3.05),
    2: (6.98, 4.57, None, 2.64, 5.91, 7.63, 3.87, 2.96),
    3: (10.7, 5.35, None, 4.94, 3.62, 5.96, 5.29, 3.22),
    4: (16.98, 4.72, None, 6.79, 1.74, 3.58, 7.83, 3.05),
    5: (24.42, 5.98, None, 7.78, 0.79, 0.79, 10.04, 3.63),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.30296e-05, -1.72516e-07, -4.57973e-08, -3.65013e-11),
    6: (0.086, 1.58156e-04, -6.04002e-07, -2.35725e-08, -1.70443e-10),
    8: (0.0, -8.39738e-05, -8.3907e-06, 1.61015e-06, -7.56838e-08),
    9: (0.0, -3.54978e-04, 4.67756e-06, 7.65112e-07, -8.00342e-08),
    14: (0.0, -4.36499e-04, 5.54224e-06, -1.82664e-07, 2.19117e-09),
    15: (0.0, 9.50329e-05, 6.87659e-06, -7.97347e-08, 0.0),
    22: (0.0, -5.9864e-05, 1.80063e-05, -4.7854e-06, 1.9782e-07),
    23: (0.0, 1.21699e-05, -4.87808e-06, -3.87705e-06, 1.8399e-07),
}  # fmt: skip


def rows(d7, d12, d13, d21, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (44.268, 0.68, (2.00069, 25.46)),  # 1
        (10.041, 2.56, None),
        (0.0, 8.05, (1.84666, 23.78)),
        (0.0, 0.2, None),
        (17.697, 2.69, (1.6935, 53.21)),  # 5
        (-11.939, -0.49, None),
        (0.0, d7, None),
        (-12.054, 0.68, (1.8061, 40.92)),
        (33.144, 0.6, None),
        (-23.549, 1.68, (1.92286, 20.88)),  # 10
        (-8.026, 0.47, (1.816, 46.62)),
        (292.962, d12, None),
        (0.0, d13, None),  # 13: stop
        (6.573, 2.75, (1.497, 81.54)),
        (-15.251, 0.2, None),  # 15
        (16.049, 3.86, (1.497, 81.54)),
        (-5.608, 0.49, (1.72916, 54.68)),
        (-91.909, 0.58, None),
        (8.366, 0.49, (2.00069, 25.46)),
        (4.072, 1.92, (1.58913, 61.14)),  # 20
        (4.667, d21, None),
        (14.08, 1.79, (1.53071, 55.6)),
        (-87.113, d23, None),
        (0.0, 0.49, (1.51633, 64.14)),
        (0.0, 0.49, None),  # 25
        (0.0, 0.49, (1.51633, 64.14)),
        (0.0, 0.36, None),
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
