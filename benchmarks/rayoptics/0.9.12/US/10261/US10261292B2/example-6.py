"""US10261292B2/example-6: zoom lens, 18 elements, 71.8 to 171 mm, f/4.5 to 5.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d15, d20, d32
    1: (71.8, 4.5, 16.75, 3.41, 41.25, 39.991384),
    2: (105.0, 5.02, None, 11.93, 23.9, 48.835723),
    3: (171.0, 5.79, 7.05, 21.27, 1.45, 61.971696),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 1.74289e-06, 2.00431e-10, 5.51463e-13, -4.96767e-16),
    6: (-1.0, -3.26357e-08, -1.38284e-10, 4.82201e-13, -5.68295e-16),
    9: (-1.0, 1.19375e-07, 1.02375e-10, -1.3046e-13, 6.50329e-17),
}  # fmt: skip


def rows(d15, d20, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (68.6, 2.53, (1.58913, 61.22)),  # 1
        (35.8, 0.2, (1.56093, 36.78)),
        (32.34, 13.85, None),
        (52.37, 6.0, (1.80518, 25.45)),
        (144.78, 5.73, None),  # 5
        (-102.97, 0.2, (1.56093, 36.78)),
        (-101.81, 1.8, (1.801, 34.92)),
        (280.66, 1.14, None),
        (57.06, 7.0, (1.62299, 58.12)),
        (-203.38, 0.1, None),  # 10
        (110.95, 1.84, (1.79504, 28.69)),
        (33.46, 9.27, (1.5168, 63.88)),
        (-307.44, 0.1, None),
        (105.46, 3.57, (1.67003, 47.14)),
        (266.5, d15, None),  # 15
        (-107.44, 1.45, (1.6968, 55.52)),
        (28.18, 4.03, (1.80809, 22.74)),
        (55.52, 3.0, None),
        (-97.19, 1.45, (1.62299, 58.12)),
        (-1286.06, d20, None),  # 20
        (0.0, 1.5, None),  # 21: stop
        (139.85, 3.23, (1.49782, 82.57)),
        (-81.58, 0.1, None),
        (40.98, 6.05, (1.49782, 82.57)),
        (-86.02, 1.41, (1.902, 25.28)),  # 25
        (-1151.85, 38.13, None),
        (369.17, 3.73, (1.7552, 27.57)),
        (-93.42, 4.11, None),
        (86.11, 3.02, (1.5168, 63.88)),
        (203.6, 2.98, None),  # 30
        (-33.74, 1.41, (1.7725, 49.62)),
        (-564.45, d32, None),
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
