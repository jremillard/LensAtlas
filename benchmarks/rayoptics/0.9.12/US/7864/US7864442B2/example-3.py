"""US7864442B2/example-3: zoom lens, 12 elements, 5.15 to 73.5 mm, f/3.6 to 5.61. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d10, d17, d19, d25
    1: (5.15, 3.6, 38.4, 0.612, 32.669, 3.298, 3.7, 0.367326),
    2: (19.57, 4.79, 11.0, 15.088, 13.664, 5.315, 7.558, 0.382728),
    3: (73.5, 5.61, 3.0, 25.236, 0.872, 7.186, 9.302, 0.370788),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    18: (0.0, -1.2693e-03, 2.61822e-04, -4.38475e-05, 3.41503e-06, -7.49444e-08, 0.0),
    19: (0.0, -8.3274e-04, 2.21082e-04, -2.51488e-05, 4.10754e-07, 9.16286e-08, 0.0),
    20: (0.0, 5.47686e-04, 4.87263e-05, -1.29603e-06, 1.05508e-08, -2.56629e-10, 1.92806e-11),
    21: (0.0, 5.70308e-04, 2.93265e-05, 1.39433e-08, 1.30545e-08, -2.21295e-09, 6.30045e-11),
}  # fmt: skip


def rows(d5, d10, d17, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (68.814, 1.5, (1.84666, 23.8)),  # 1
        (31.56, 6.81, (1.48749, 70.4)),
        (-244.308, 0.2, None),
        (27.59, 3.33, (1.804, 46.6)),
        (80.342, d5, None),  # 5
        (81.585, 0.9, (1.83481, 42.7)),
        (8.243, 6.1, None),
        (-21.408, 0.8, (1.51742, 52.4)),
        (11.472, 2.37, (1.92286, 20.9)),
        (32.598, d10, None),  # 10
        (24.128, 1.31, (1.883, 40.8)),
        (-70.569, 0.2, None),
        (0.0, 0.05, None),  # 13: stop
        (11.082, 2.36, (1.51633, 64.2)),
        (-11.082, 2.95, (1.80611, 40.7)),  # 15
        (7.215, 2.39, (1.58913, 61.2)),
        (-11.95, d17, None),
        (33.591, 1.0, (1.607, 27)),
        (7.201, d19, None),
        (-39.371, 2.31, (1.525, 56)),  # 20
        (-8.515, 1.0, None),
        (0.0, 0.5, (1.5231, 54)),
        (0.0, 4.41, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, d25, None),  # 25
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
