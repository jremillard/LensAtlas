"""US11841489B2/example-3: zoom lens, 23 elements, 24.76 to 387.85 mm, f/3.6 to 6.5. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d7, d15, d24, d29, d34, d37, d39, d41
    1: (24.76, 3.6, 39.49, 0.8, 36.55, 1.0, 5.94, 1.19, 21.84, 1.05, 12.35),
    2: (83.42, 5.1, 14.54, 35.74, 17.95, 2.89, 4.04, 1.58, 13.95, 8.54, 51.91),
    3: (387.85, 6.5, 3.19, 79.26, 0.79, 5.44, 1.5, 1.73, 21.35, 36.0, 46.44),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 3.75838e-06, 1.01163e-09, -2.2519e-11, 6.72743e-14),
    33: (0.0, -2.30192e-05, -1.02293e-08, 0.0, 0.0),
    34: (0.0, 7.93294e-06, -2.74475e-08, 2.05118e-11, 0.0),
    38: (0.0, -3.40508e-05, 1.11351e-07, 0.0, 0.0),
    39: (0.0, -3.59306e-05, 1.49211e-07, -2.96761e-10, 4.90321e-13),
}  # fmt: skip


def rows(d7, d15, d24, d29, d34, d37, d39, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (225.74, 1.6, (1.834, 37.2)),  # 1
        (108.865, 6.89, (1.43875, 94.7)),
        (-1600.0, 0.15, None),
        (134.358, 5.0, (1.43875, 94.7)),
        (2064.513, 0.15, None),  # 5
        (80.623, 6.63, (1.43875, 94.7)),
        (448.566, d7, None),
        (397.426, 1.0, (1.883, 40.8)),
        (20.687, 7.82, None),
        (-37.394, 0.8, (1.72916, 54.7)),  # 10
        (118.335, 0.31, None),
        (60.61, 5.48, (1.76182, 26.5)),
        (-33.73, 1.26, None),
        (-23.918, 1.0, (1.53775, 74.7)),
        (-161.887, d15, None),  # 15
        (34.423, 3.74, (1.85478, 24.8)),
        (160.877, 2.5, None),
        (0.0, 0.0, None),  # 18: stop
        (41.44, 1.2, (1.92286, 20.9)),
        (21.729, 5.67, (1.48749, 70.2)),  # 20
        (341.505, 0.15, None),
        (35.787, 5.42, (1.497, 81.5)),
        (-54.438, 1.0, (2.001, 29.1)),
        (-132.964, d24, None),
        (-839.627, 1.0, (1.95375, 32.3)),  # 25
        (58.544, 1.77, None),
        (-88.361, 1.0, (1.762, 40.1)),
        (24.743, 4.0, (1.85478, 24.8)),
        (371.204, d29, None),
        (26.029, 7.41, (1.48749, 70.2)),  # 30
        (-26.003, 1.0, (1.95375, 32.3)),
        (-211.831, 2.0, None),
        (36.433, 7.2, (1.58313, 59.4)),
        (-31.674, d34, None),
        (69.957, 2.71, (1.8081, 22.8)),  # 35
        (-273.805, 1.0, (1.804, 46.5)),
        (24.333, d37, None),
        (-32.78, 1.2, (1.58313, 59.4)),
        (-278.467, d39, None),
        (348.028, 2.86, (1.72047, 34.7)),  # 40
        (-138.495, d41, None),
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
