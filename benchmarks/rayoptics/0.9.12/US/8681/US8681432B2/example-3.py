"""US8681432B2/example-3: zoom lens, 10 elements, 18.15 to 68.98 mm, f/3.01 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d3, d9, d17, d19
    1: (18.15, 3.01, 33.4, 3.51, 24.23, 19.7, 6.04),
    2: (35.01, 4.21, 21.23, 11.6, 10.21, 35.26, 3.17),
    3: (68.98, 6.0, 11.15, 28.63, 0.29, 45.34, 6.52),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.664673, -2.66584e-05, -1.11672e-07, 2.13129e-09, -6.68542e-11),
    11: (27263400000.0, 9.35359e-05, -1.27741e-06, 0.0, 0.0),
    12: (5.41428, 3.27539e-06, -1.4223e-06, -1.04263e-08, 0.0),
    18: (0.0, 2.71294e-06, -1.23055e-09, 5.69183e-11, -1.66408e-13),
}  # fmt: skip


def rows(d3, d9, d17, d19):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (54.83, 1.85, (1.84666, 23.8)),  # 1
        (39.339, 5.95, (1.7725, 49.6)),
        (232.979, d3, None),
        (500.821, 1.62, (1.883, 40.8)),
        (16.315, 7.9, None),  # 5
        (-61.217, 1.22, (1.6968, 55.5)),
        (40.459, 0.44, None),
        (29.325, 4.42, (1.84666, 23.8)),
        (-3565.265, d9, None),
        (17.394, 4.73, (1.7725, 49.6)),  # 10
        (0.0, 0.12, None),
        (22.023, 3.81, (1.854, 40.4)),
        (-74.918, 0.58, (1.78472, 25.7)),
        (11.228, 1.76, None),
        (-57.54, 2.47, (1.56907, 71.3)),  # 15
        (-24.163, 1.16, None),
        (0.0, d17, None),  # 17: stop
        (84.311, 4.19, (1.6779, 55.3)),
        (-89.71, d19, None),
        (0.0, 2.3, (1.51633, 64.1)),  # 20
        (0.0, 1.47, (1.51633, 64.1)),
        (0.0, 0.69, None),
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
