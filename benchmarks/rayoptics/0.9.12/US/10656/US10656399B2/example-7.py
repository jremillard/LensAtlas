"""US10656399B2/example-7: zoom lens, 19 elements, 4.85 to 266.49 mm, f/1.81 to 5.59. RayOptics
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
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d10, d18, d28, d31
    1: (4.85, 1.81, 28.265, 0.57, 53.52, 2.37, 17.9),
    2: (35.96, 3.09, 4.04, 38.9, 15.18, 11.87, 8.4),
    3: (266.49, 5.59, 0.555, 53.09, 0.99, 2.71, 17.56),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -1.97798e-04, 1.37448e-05, -1.71575e-07),
    14: (0.0, -2.2007e-04, 1.39515e-05, -2.09947e-07),
    20: (0.0, -1.78859e-05, 4.4575e-08, 0.0),
    21: (0.0, 3.06858e-05, 1.18572e-08, 0.0),
    27: (0.0, 1.68928e-06, 4.70097e-08, 0.0),
    28: (0.0, 3.40371e-05, 5.21061e-08, 0.0),
    31: (0.0, -4.94952e-05, -9.36973e-07, 0.0),
}  # fmt: skip


def rows(d10, d18, d28, d31):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (138.101, 1.2, (1.7725, 49.6)),  # 1
        (70.04, 6.83, (1.43875, 94.93)),
        (-234.969, 0.1, None),
        (170.536, 1.2, (1.6968, 55.53)),
        (52.362, 6.51, (1.43875, 94.93)),  # 5
        (1000.293, 0.08, None),
        (50.457, 5.92, (1.43875, 94.93)),
        (279.343, 0.08, None),
        (48.644, 4.62, (1.43875, 94.93)),
        (133.734, d10, None),  # 10
        (32.333, 0.4, (2.001, 29.13)),
        (8.555, 3.23, None),
        (-21.075, 0.89, (1.85135, 40.1)),
        (14.304, 0.24, None),
        (12.577, 2.95, (1.84666, 23.78)),  # 15
        (-13.891, 0.81, None),
        (-9.769, 0.4, (1.6779, 55.34)),
        (575.921, d18, None),
        (0.0, 0.97, None),  # 19: stop
        (20.415, 4.04, (1.58313, 59.38)),  # 20
        (-38.932, 4.7, None),
        (48.5, 0.81, (1.90043, 37.37)),
        (13.66, 5.88, (1.43875, 94.93)),
        (-13.84, 0.1, None),
        (-13.608, 0.57, (1.83481, 42.73)),  # 25
        (-28.664, 0.08, None),
        (26.752, 3.76, (1.4971, 81.56)),
        (-17.976, d28, None),
        (-68.232, 1.4, (1.84666, 23.78)),
        (-20.926, 0.4, (1.58313, 59.38)),  # 30
        (8.467, d31, None),
        (9.962, 0.81, (2.00069, 25.46)),
        (7.143, 3.23, (1.58313, 59.38)),
        (-34.684, 0.81, None),
        (0.0, 1.21, (1.51633, 64.14)),  # 35
        (0.0, 5.77, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
