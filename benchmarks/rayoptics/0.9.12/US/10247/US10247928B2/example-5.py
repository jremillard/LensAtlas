"""US10247928B2/example-5: zoom lens, 11 elements, 3.4 to 11.03 mm, f/1.9 to 3.62. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d14, d16, d22
    1: (3.4, 1.9, 45.875, 25.43, 2.2, 2.2, 2.25),
    2: (7.45, 3.0, None, 13.2, 3.47, 14.27, 1.15),
    3: (16.33, 4.27, None, 2.1, 14.15, 15.07, 0.76),
    4: (5.03, 2.42, None, 19.26, 2.28, 8.93, 1.62),
    5: (11.03, 3.62, None, 7.38, 6.65, 17.15, 0.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -4.67636e-04, 1.45795e-05, -1.35681e-07, 6.56469e-10),
    4: (0.0, -6.60704e-04, 1.63425e-05, -1.12613e-07, 0.0),
    10: (0.0, -1.81243e-05, 1.1193e-07, 0.0, 0.0),
    11: (0.0, 1.00711e-04, 0.0, 0.0, 0.0),
    21: (0.0, -4.5017e-04, 1.54361e-05, -3.77395e-07, 0.0),
    22: (0.0, 5.14215e-04, 1.2925e-05, -4.33391e-07, 0.0),
}  # fmt: skip


def rows(d8, d14, d16, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (21.828, 1.0, (1.7432, 49.34)),  # 1
        (8.493, 2.63, None),
        (15.385, 1.2, (1.7432, 49.34)),
        (9.19, 5.72, None),
        (-14.127, 0.5, (1.66672, 48.32)),  # 5
        (43.14, 0.59, None),
        (37.628, 3.2, (1.94595, 17.98)),
        (-61.446, d8, None),
        (0.0, 0.4, None),  # 9: stop
        (17.806, 4.95, (1.7432, 49.34)),  # 10
        (-34.544, 3.05, None),
        (50.595, 0.5, (1.84666, 23.78)),
        (10.906, 4.66, (1.497, 81.54)),
        (-13.576, d14, None),
        (570.648, 0.5, (1.497, 81.54)),  # 15
        (12.371, d16, None),
        (8.674, 1.52, (1.91082, 35.25)),
        (14.437, 0.96, None),
        (-74.625, 0.5, (1.715, 37)),
        (7.909, 1.22, None),  # 20
        (9.461, 4.0, (1.575, 55.8)),
        (-7.949, d22, None),
        (0.0, 1.32, (1.51633, 64.14)),
        (0.0, 0.84, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 25
        (0.0, 0.19, None),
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
