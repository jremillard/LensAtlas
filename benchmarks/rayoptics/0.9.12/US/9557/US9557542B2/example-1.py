"""US9557542B2/example-1: zoom lens, 13 elements, 14.24 to 97.85 mm, f/3.92 to 6.42. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d6, d14, d22, d26
    1: (14.24, 3.92, 42.853, 0.5, 24.72, 3.6, 15.29),
    2: (23.01, 4.71, None, 3.09, 14.59, 4.3, 20.12),
    3: (37.51, 5.19, None, 9.54, 7.47, 5.77, 21.21),
    4: (60.46, 5.16, None, 18.02, 3.61, 5.37, 21.6),
    5: (97.85, 6.42, None, 21.8, 1.5, 2.4, 34.79),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -3.12993e-04, 2.62518e-06, -2.13001e-08, 5.04146e-11),
    10: (0.0, -2.93713e-04, 3.069e-06, -2.67107e-08, 1.05948e-10),
    14: (0.0, -5.27708e-05, 8.61739e-08, 0.0, 0.0),
    16: (-0.635, 6.37055e-05, 5.99251e-07, 8.04546e-09, 0.0),
    17: (0.0, 1.39205e-04, -9.24474e-07, 0.0, 0.0),
    21: (0.0, -5.47595e-05, -4.65279e-07, 6.94184e-09, 0.0),
    22: (0.0, 8.98292e-05, 2.5441e-07, 2.15866e-08, 0.0),
    25: (0.0, -1.98813e-05, -1.62526e-07, -4.76192e-09, 0.0),
    26: (0.0, -3.44458e-05, 1.54369e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d22, d26):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (72.032, 1.1, (2.00069, 25.46)),  # 1
        (41.649, 0.11, None),
        (41.52, 4.81, (1.497, 81.61)),
        (-351.575, 0.1, None),
        (27.472, 3.78, (1.72916, 54.68)),  # 5
        (80.0, d6, None),
        (155.813, 0.9, (1.91082, 35.25)),
        (10.39, 5.05, None),
        (330.772, 0.8, (1.85135, 40.1)),
        (26.166, 0.62, None),  # 10
        (42.148, 2.4, (1.95906, 17.47)),
        (-47.963, 0.33, None),
        (-45.405, 0.8, (1.85135, 40.1)),
        (-176.808, d14, None),
        (0.0, 1.0, None),  # 15: stop
        (8.128, 3.32, (1.58313, 59.38)),
        (-53.435, 0.22, None),
        (26.421, 1.44, (1.497, 81.61)),
        (-45.343, 0.8, (1.883, 40.76)),
        (7.739, 1.12, None),  # 20
        (10.233, 3.65, (1.497, 81.61)),
        (-12.827, d22, None),
        (-262.263, 0.8, (1.741, 52.64)),
        (11.953, 1.23, None),
        (11.852, 1.46, (1.52542, 55.78)),  # 25
        (19.596, d26, None),
        (0.0, 2.66, (1.51633, 64.14)),
        (0.0, 1.0, None),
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
