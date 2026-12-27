"""US8004772B2/table-26: zoom lens, 8 elements, 6.002 to 28.373 mm, f/3.44 to 6.33. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d19
    1: (6.0022, 3.4437, 34.9812, 14.2069, 2.936, 4.2102, 0.461277),
    2: (13.0594, 5.55842, None, 4.6883, 10.1917, 3.6751, 0.405634),
    3: (28.3731, 6.33102, None, 0.2, 24.3632, 2.9905, 0.371709),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 5.76012e-05, 8.73773e-07, 0.0, 0.0, 0.0, 0.0),
    2: (-1.43352, 6.73429e-04, -1.70436e-07, 1.25757e-07, 3.13106e-08, -1.68591e-09, 3.01568e-11),
    5: (0.0, -4.98245e-04, 4.02131e-06, -1.18557e-05, 2.68271e-06, -2.79815e-07, 1.08519e-08),
    15: (0.0, -3.33092e-05, 2.24255e-05, -2.42474e-06, 1.37066e-07, -2.99454e-09, 0.0),
}  # fmt: skip


def rows(d4, d13, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (76.42751, 1.0, (1.8047, 41)),  # 1
        (6.64817, 1.48, None),
        (7.75447, 1.6, (1.92286, 20.9)),
        (10.50123, d4, None),
        (5.5357, 1.5, (1.80434, 40.8)),  # 5
        (-674.5214, 0.3, None),
        (10.79499, 1.1, (1.72916, 54.7)),
        (-15.59648, 0.01, (1.56732, 42.8)),
        (-15.59648, 0.4, (1.76182, 26.6)),
        (4.0, 0.64, None),  # 10
        (40.99489, 1.1, (1.80146, 40.2)),
        (-40.99489, 0.3, None),
        (0.0, d13, None),  # 13: stop
        (-53.29376, 1.33, (1.68863, 52.8)),
        (-12.58029, d15, None),  # 15
        (0.0, 0.28, (1.5168, 64.2)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, d19, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
