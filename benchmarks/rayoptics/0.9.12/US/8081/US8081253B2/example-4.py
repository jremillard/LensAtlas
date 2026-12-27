"""US8081253B2/example-4: zoom lens, 6 elements, 4.75 to 16.63 mm, f/2.96 to 6.16. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d9, d13
    1: (4.75, 2.96, 39.08, 12.6, 2.3, 3.24),
    2: (7.51, 3.72, None, 7.11, 5.41, 2.8),
    3: (16.63, 6.16, None, 1.6, 14.09, 2.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 9.5387e-04, -1.82491e-05, 9.03444e-09, 2.97648e-09),
    2: (0.48, 4.91521e-04, -3.93247e-06, -7.5024e-07, -4.68586e-08),
    6: (-1.448, 1.68446e-03, 5.28303e-06, -1.50101e-05, 1.409e-06),
    7: (0.0, -7.336e-04, 1.2172e-05, 1.45238e-06, 0.0),
    9: (0.0, 3.00679e-03, 3.47555e-04, 0.0, 0.0),
    10: (0.0, -3.3353e-04, 5.44978e-05, 0.0, 0.0),
    13: (-0.522, 8.89558e-05, 3.35121e-05, 2.97775e-07, 0.0),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-40.267, 0.75, (1.8061, 40.92)),  # 1
        (6.106, 1.88, None),
        (8.717, 1.35, (1.92286, 18.9)),
        (16.0, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (3.893, 1.77, (1.55606, 64.53)),
        (-21.375, 0.1, None),
        (6.044, 1.5, (2.10225, 16.8)),
        (3.352, d9, None),
        (-10.0, 0.8, (1.52542, 55.78)),  # 10
        (-12.572, 0.1, None),
        (-34.726, 1.57, (1.52542, 55.78)),
        (-7.254, d13, None),
        (0.0, 0.5, (1.54771, 62.84)),
        (0.0, 0.5, None),  # 15
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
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
