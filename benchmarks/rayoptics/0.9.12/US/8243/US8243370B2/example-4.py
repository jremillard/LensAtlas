"""US8243370B2/example-4: zoom lens, 9 elements, 6.12 to 21 mm, f/2.06 to 5.06. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d17, d19
    1: (6.12, 2.06, 34.08, 17.93, 4.73, 3.4),
    2: (13.49, 3.67, 19.02, 6.04, 13.72, 3.41),
    3: (21.0, 5.06, 12.49, 2.59, 23.03, 3.09),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-754512000.0, -7.92076e-05, 1.37788e-06, -8.343e-09, 6.51295e-12),
    2: (-2.23444, 6.60364e-04, -8.78286e-06, 1.77727e-07, -1.5588e-09),
    7: (-0.310882, -4.88442e-05, 1.70793e-07, -2.2434e-08, 7.27768e-10),
    8: (7217.68, -1.37404e-05, 5.61129e-07, 1.03849e-08, -3.42753e-09),
    18: (0.182166, 2.6387e-05, -2.2157e-07, -5.9253e-09, 0.0),
    19: (-141.474, 2.19192e-05, 5.56289e-07, -1.94427e-08, 0.0),
}  # fmt: skip


def rows(d4, d17, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (13061.912, 1.5, (1.84954, 40.1)),  # 1
        (6.285, 2.57, None),
        (12.282, 1.9, (1.92286, 18.9)),
        (28.59, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (0.0, 0.4, None),
        (7.451, 2.7, (1.76414, 49)),
        (384.175, 0.15, None),
        (7.835, 2.1, (1.6968, 55.5)),
        (-31.213, 0.5, (2.0033, 28.3)),  # 10
        (4.838, 1.09, None),
        (18.613, 1.6, (1.744, 44.8)),
        (-11.5, 0.5, (1.7725, 49.6)),
        (22.093, 0.5, None),
        (15.705, 1.25, (1.7725, 49.6)),  # 15
        (-69.049, 0.0, None),
        (0.0, d17, None),
        (21.713, 2.0, (1.58313, 59.4)),
        (-124.152, d19, None),
        (0.0, 1.0, (1.51633, 64.1)),  # 20
        (0.0, 0.6, None),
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
