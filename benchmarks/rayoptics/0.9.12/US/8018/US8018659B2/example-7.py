"""US8018659B2/example-7: zoom lens, 12 elements, 6.054 to 29.959 mm, f/3.58 to 5.9. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d8, d13, d14, d19, d21
    1: (6.05384, 3.5818, 36.7, 0.69744, 8.75348, 6.58723, 3.86314, 4.89004),
    2: (13.53302, 3.9354, 15.5, 5.70509, 3.75399, 5.51434, 4.16093, 5.66351),
    3: (29.95922, 5.9, 7.1, 8.0362, 1.41439, 1.20483, 12.63108, 1.50446),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.3202, 1.2174e-05, 6.3672e-08, -6.8681e-10),
    11: (-0.2788, 3.9206e-04, -5.736e-05, 2.8799e-06),
    12: (-1.0, 2e-04, 0.0, 0.0),
    13: (0.0225, 3.0156e-04, -4.7185e-05, 2.8163e-06),
    15: (-0.5926, -3.5989e-05, -7.2139e-07, 1.171e-06),
    16: (-0.7618, 4.1404e-04, -1.0699e-06, 1.5036e-06),
    20: (-0.7017, -1.5674e-04, 6.6734e-06, -3.1995e-07),
}  # fmt: skip


def rows(d8, d13, d14, d19, d21):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (70.9333, 1.0, (2.14352, 17.77)),  # 1
        (13.8272, 1.7, None),
        (0.0, 9.8, (2.14352, 17.77)),
        (0.0, 0.2, None),
        (40.801, 2.2, (1.7432, 49.34)),  # 5
        (-23.9074, 0.15, None),
        (17.1132, 1.8, (1.8061, 40.92)),
        (-518.0523, d8, None),
        (-27.8003, 0.5, (1.816, 46.62)),
        (12.0815, 0.9, None),  # 10
        (-15.446, 0.6, (1.6935, 53.21)),
        (10.824, 0.5, (1.73, 16.5)),
        (141.6381, d13, None),
        (0.0, d14, None),  # 14: stop
        (6.223, 2.5, (1.83481, 42.71)),  # 15
        (-23.3251, 0.15, None),
        (10.1846, 1.6, (1.6968, 55.53)),
        (-24.9318, 0.5, (2.00069, 25.46)),
        (4.3329, d19, None),
        (8.9455, 1.6, (1.5254, 56.25)),  # 20
        (26.3255, d21, None),
        (-49.4362, 0.6, (2.14352, 17.77)),
        (20.079, 2.0, (1.51633, 64.14)),
        (-9.8555, 0.6, None),
        (0.0, 0.8, (1.51633, 64.14)),  # 25
        (0.0, 0.501, None),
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
