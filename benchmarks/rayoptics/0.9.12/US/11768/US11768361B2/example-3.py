"""US11768361B2/example-3: zoom lens, 21 elements, 24.72 to 232.8 mm, f/4.12 to 6.41. RayOptics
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
STOP = 14  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d13, d24, d31, d34, d37
    1: (24.72, 4.12, 37.55, 1.35, 22.27, 8.55, 3.81, 15.15, 15.78),
    2: (85.0, 5.66, 14.28, 32.74, 8.68, 3.25, 4.58, 14.65, 44.87),
    3: (232.8, 6.41, 5.31, 59.27, 2.35, 1.0, 1.55, 17.54, 57.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    25: (0.0, -3.69552e-06, -1.82063e-07, 1.0613e-09, -1.28998e-11, 3.91238e-14),
    26: (0.0, 2.6906e-05, -1.86518e-07, 9.14337e-10, -1.126e-11, 3.51294e-14),
}  # fmt: skip


def rows(d5, d13, d24, d31, d34, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (131.12, 1.85, (1.90366, 31.3)),  # 1
        (68.31, 8.5, (1.497, 81.5)),
        (-753.163, 0.15, None),
        (68.747, 6.49, (1.618, 63.4)),
        (673.951, d5, None),  # 5
        (254.617, 1.28, (1.8515, 40.8)),
        (20.691, 4.73, None),
        (-57.767, 1.09, (1.8515, 40.8)),
        (47.35, 0.58, None),
        (36.202, 4.53, (1.92286, 20.9)),  # 10
        (-61.289, 0.8, None),
        (-33.271, 1.03, (1.7725, 49.6)),
        (337.961, d13, None),
        (0.0, 0.35, None),  # 14: stop
        (27.127, 3.03, (1.76182, 26.5)),  # 15
        (-1171.527, 0.15, None),
        (19.79, 3.52, (1.58144, 40.8)),
        (2966.939, 0.82, (2.001, 29.1)),
        (20.527, 2.68, None),
        (35.971, 0.8, (2.00069, 25.5)),  # 20
        (18.98, 4.14, (1.72, 43.7)),
        (-63.414, 2.19, None),
        (-26.193, 0.8, (2.001, 29.1)),
        (-161.735, d24, None),
        (45.834, 2.42, (1.5311, 55.9)),  # 25
        (249.12, 0.9, None),
        (-168.391, 1.25, (1.85478, 24.8)),
        (173.745, 5.51, (1.59282, 68.6)),
        (-26.675, 0.15, None),
        (45.614, 6.21, (1.497, 81.5)),  # 30
        (-45.413, d31, None),
        (93.69, 1.83, (1.8, 29.8)),
        (332.137, 1.1, (1.64, 60.1)),
        (23.511, d34, None),
        (-52.595, 1.28, (1.83481, 42.7)),  # 35
        (55.809, 5.36, (1.84666, 23.9)),
        (-108.959, d37, None),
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
