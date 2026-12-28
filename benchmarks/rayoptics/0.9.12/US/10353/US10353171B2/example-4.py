"""US10353171B2/example-4: zoom lens, 18 elements, 24.72 to 101.89 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d24, d26, d28, d30
    1: (24.72, 4.12, 41.19, 0.7, 32.05, 2.24, 11.82, 0.79, 0.79),
    2: (60.36, 4.12, 19.72, 22.69, 12.53, 2.49, 11.57, 15.17, 7.45),
    3: (101.89, 4.12, 11.99, 40.35, 4.85, 1.0, 13.06, 16.86, 19.28),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 6.53773e-06, -1.12142e-08, 2.35316e-11, -3.77465e-14, 2.66659e-17),
    15: (0.0, 1.55231e-05, -2.87309e-08, 2.20515e-11, -1.77413e-13, 0.0),
    24: (0.0, 2.54826e-05, 5.96854e-08, -7.03456e-10, 1.54199e-12, 0.0),
    27: (0.0, -4.25162e-06, -3.98601e-07, 1.32578e-09, 1.61897e-12, -9.58394e-14),
    28: (0.0, -3.65848e-06, -3.41509e-07, 2.38399e-09, -1.18165e-11, 1.84765e-14),
}  # fmt: skip


def rows(d5, d11, d24, d26, d28, d30):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (429.229, 1.8, (1.84666, 23.8)),  # 1
        (129.679, 5.26, (1.72916, 54.7)),
        (-2279.753, 0.15, None),
        (63.144, 6.14, (1.72916, 54.7)),
        (181.719, d5, None),  # 5
        (444.999, 1.8, (1.76802, 49.2)),
        (18.334, 12.32, None),
        (-28.007, 0.9, (1.497, 81.5)),
        (-87.991, 0.15, None),
        (54.487, 2.54, (1.89286, 20.4)),  # 10
        (197.466, d11, None),
        (0.0, 0.5, None),  # 12: stop
        (21.758, 0.8, (1.883, 40.8)),
        (15.435, 8.36, (1.58313, 59.4)),
        (-56.674, 0.99, None),  # 15
        (-101.283, 0.8, (1.762, 40.1)),
        (18.419, 3.45, (2.00069, 25.5)),
        (39.245, 1.67, None),
        (18.103, 0.8, (2.001, 29.1)),
        (12.952, 9.83, (1.53775, 74.7)),  # 20
        (-82.34, 0.15, None),
        (76.8, 0.8, (1.85478, 24.8)),
        (28.145, 4.03, (1.58313, 59.4)),
        (-50.736, d24, None),
        (58.045, 0.8, (1.5725, 57.7)),  # 25
        (17.128, d26, None),
        (-23.79, 1.5, (1.58313, 59.4)),
        (-93.823, d28, None),
        (-63.749, 4.68, (1.883, 40.8)),
        (-32.022, d30, None),  # 30
        (155.829, 1.91, (1.83481, 42.7)),
        (351.247, 14.13, None),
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
