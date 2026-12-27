"""US8199412B2/example-5: zoom lens, 11 elements, 5.13 to 24.36 mm, f/3.99 to 5.99. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d7, d12, d13, d21, d23
    1: (5.13, 3.99, 37.685, 1.05, 8.27, 9.37, 2.51, 2.86),
    2: (7.16, 4.63, None, 2.85, 6.46, 7.76, 4.14, 2.84),
    3: (10.82, 5.31, None, 5.34, 3.99, 6.19, 5.34, 3.2),
    4: (17.13, 4.78, None, 7.33, 1.98, 3.75, 7.86, 3.12),
    5: (24.36, 5.99, None, 8.37, 0.95, 0.95, 10.16, 3.63),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 3.64858e-06, -1.83257e-06, 1.0523e-07, -3.19943e-09),
    6: (0.0, 1.54747e-04, -2.12125e-06, 1.11612e-07, -3.0712e-09),
    8: (0.0, -2.93079e-04, 1.70515e-05, -4.32202e-07, -1.9488e-09),
    9: (0.0, -5.5353e-04, 2.96255e-05, -1.02726e-06, -1.82092e-09),
    14: (0.0, -6.018e-04, 2.02955e-06, -3.78318e-07, -5.72163e-10),
    15: (0.0, 3.62117e-04, 1.47008e-06, -2.56178e-07, 0.0),
    22: (0.0, 3.32803e-04, -2.78018e-06, -1.08216e-06, 3.36353e-09),
    23: (0.0, 4.97492e-04, -1.65694e-05, -9.73472e-07, 5.71606e-09),
}  # fmt: skip


def rows(d7, d12, d13, d21, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (56.0, 0.7, (2.00069, 25.46)),  # 1
        (10.344, 2.53, None),
        (0.0, 8.17, (1.84666, 23.78)),
        (0.0, 0.2, None),
        (17.89, 2.73, (1.693, 53.14)),  # 5
        (-12.358, -0.5, None),
        (0.0, d7, None),
        (-14.03, 0.7, (1.74283, 49.33)),
        (23.985, 0.67, None),
        (-27.503, 1.77, (1.92286, 20.88)),  # 10
        (-8.238, 0.5, (1.883, 40.76)),
        (38553.003, d12, None),
        (0.0, d13, None),  # 13: stop
        (6.817, 3.07, (1.4965, 81.61)),
        (-10.469, 0.2, None),  # 15
        (14.0, 3.07, (1.497, 81.54)),
        (-14.0, 0.5, (1.58144, 40.75)),
        (150.454, 0.59, None),
        (30.0, 0.5, (1.90366, 31.32)),
        (4.092, 1.98, (1.48749, 70.23)),  # 20
        (5.494, d21, None),
        (14.051, 2.14, (1.53071, 55.6)),
        (-38.693, d23, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),  # 25
        (0.0, 0.5, (1.51633, 64.14)),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
