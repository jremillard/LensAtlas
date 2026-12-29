"""US9939621B2/example-2: zoom lens, 9 elements, 10.3 to 29.1 mm, f/3.56 to 5.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d6, d13, d15, d17
    1: (10.3, 3.56, 38.5, 18.251, 1.6, 5.176, 13.304046),
    2: (18.72, None, None, 7.166, 6.619, 7.408, 13.307484),
    3: (29.1, 5.66, 15.7, 2.405, 12.046, 10.576, 13.315595),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 4.841e-06, 3.023e-06, -1.926e-08, 0.0),
    4: (0.0, -3.973e-06, 3.373e-06, -2.35e-09, -2.653e-10),
    7: (0.0, -7.145e-05, -2.026e-07, 1.193e-08, 1.831e-10),
    14: (0.0, 5.024e-04, -1.733e-05, 4.606e-07, -1.011e-08),
    15: (0.0, 7.291e-04, -1.452e-05, 1.487e-07, 0.0),
    16: (0.0, 1.438e-04, 1.228e-06, -4.055e-08, 1.768e-10),
    17: (0.0, 1.467e-04, 1.368e-06, -2.735e-08, 5.125e-11),
}  # fmt: skip


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (78.484, 0.8, (1.603, 65.44)),  # 1
        (9.64, 3.089, None),
        (240.283, 1.0, (1.623, 58.163)),
        (14.94, 0.286, None),
        (11.133, 2.3, (2.001, 25.455)),  # 5
        (15.568, d6, None),
        (17.287, 2.475, (1.619, 63.854)),
        (-11.064, 0.8, (1.648, 33.723)),
        (-29.967, 1.5, None),
        (0.0, 3.054, None),  # 10: stop
        (41.552, 2.92, (1.498, 82.57)),
        (-7.477, 0.8, (1.583, 46.422)),
        (-18.335, d13, None),
        (63.143, 0.8, (1.623, 58.163)),
        (11.5, d15, None),  # 15
        (-29.401, 2.9, (1.583, 59.46)),
        (-11.497, d17, None),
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
    lens = build(table, focal / (f_number or 4), angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
