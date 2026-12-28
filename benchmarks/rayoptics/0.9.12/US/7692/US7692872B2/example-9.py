"""US7692872B2/example-9: zoom lens, 10 elements, 5.12 to 48.78 mm, f/3.31 to 5.98. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d15, d17
    1: (5.12, 3.31, 39.87, 0.2, 16.21, 3.58, 3.7),
    2: (8.8, 4.22, 23.565, 3.69, 11.97, 8.13, 3.35),
    3: (15.86, 5.07, 13.47, 8.52, 8.29, 12.29, 3.58),
    4: (28.09, 5.79, 7.79, 13.22, 5.34, 15.58, 3.47),
    5: (48.78, 5.98, 4.53, 17.06, 1.28, 16.39, 3.35),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 6.29279e-06, 8.10385e-10, -8.17382e-11, 3.01198e-13),
    6: (0.487, 7.46193e-05, 7.43989e-06, -3.77797e-07, 5.21077e-09),
    9: (-2.956, -3.42179e-04, 1.31938e-09, -7.1939e-09, -3.76676e-09),
    11: (0.984, -1.22535e-03, -3.59267e-05, -2.57618e-06, -2.81953e-08),
    12: (-9.994, 3.06117e-04, 4.59705e-06, -1.85219e-06, 2.64829e-07),
    16: (0.0, 6.74779e-05, -8.77704e-07, 0.0, 0.0),
    17: (0.0, 8.71693e-05, -3.04534e-06, 3.89734e-08, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (25.88, 0.8, (2.0017, 20.64)),  # 1
        (17.671, 3.62, (1.7725, 49.6)),
        (-164.365, d3, None),
        (-180.336, 0.6, (1.83215, 52.64)),
        (6.048, 0.24, (1.63494, 23.22)),  # 5
        (7.067, 2.71, None),
        (-91.586, 1.36, (2.10225, 16.79)),
        (-23.544, 0.7, (1.83481, 42.71)),
        (195.656, d9, None),
        (0.0, 0.3, None),  # 10: stop
        (5.583, 2.38, (1.6935, 53.21)),
        (-19.917, 0.1, None),
        (5.59, 1.46, (1.497, 81.54)),
        (28.691, 0.7, (2.0033, 28.27)),
        (3.526, d15, None),  # 15
        (23.217, 2.63, (1.76802, 49.24)),
        (-18.513, d17, None),
        (0.0, 0.4, (1.54771, 62.84)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 20
        (0.0, 0.4, None),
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
