"""US7199940B2/example-10: zoom lens, 15 elements, 5.82 to 44.23 mm, f/2.78 to 4.1. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d20, d25, d31
    1: (5.82, 2.78, 32.705, 1.6, 21.4272, 9.5165, 2.6562, 1.300102),
    2: (16.27, 3.17, 12.205, 13.1964, 9.832, 4.1914, 10.3094, 1.30026),
    3: (30.0, 3.51, 6.655, 18.5357, 5.8827, 3.8756, 14.5025, 1.300179),
    4: (44.23, 4.1, 4.525, 19.5242, 2.8026, 3.6555, 21.4177, 1.300243),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0227, -6.8989e-05, 1.006e-06, -6.1528e-08, 1.1967e-09),
}  # fmt: skip


def rows(d5, d13, d20, d25, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (70.1623, 1.3, (1.84666, 23.78)),  # 1
        (35.3843, 5.3, (1.6968, 55.52)),
        (-403.4706, 0.1, None),
        (23.0, 3.65, (1.49782, 82.52)),
        (56.7395, d5, None),  # 5
        (28.9849, 1.1, (1.83481, 42.72)),
        (8.4431, 2.9, None),
        (-31.5003, 1.35, (1.713, 53.85)),
        (7.7737, 0.45, None),
        (8.6356, 3.1, (1.84666, 23.78)),  # 10
        (216.9322, 0.95, None),
        (-12.3144, 1.2, (1.713, 53.85)),
        (-69.802, d13, None),
        (0.0, 0.5, None),  # 14: stop
        (17.5716, 0.9, (1.8061, 40.94)),  # 15
        (10.0, 3.2, (1.49782, 82.52)),
        (-33.3548, 0.55, None),
        (17.5774, 2.0, (1.48749, 70.24)),
        (-52.9813, 0.9, (1.56384, 60.69)),
        (50.0, d20, None),  # 20
        (18.7998, 2.5, (1.58913, 61.24)),
        (-36.7012, 1.6, None),
        (59.301, 1.2, (1.834, 37.17)),
        (9.7, 2.5, (1.48749, 70.24)),
        (-70.3391, d25, None),  # 25
        (32.9284, 1.45, (1.48749, 70.24)),
        (100.0, 2.8001, None),
        (0.0, 2.7, (1.54437, 70.51)),
        (0.0, 1.0, None),
        (0.0, 0.8, (1.5168, 64.2)),  # 30
        (0.0, d31, None),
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
