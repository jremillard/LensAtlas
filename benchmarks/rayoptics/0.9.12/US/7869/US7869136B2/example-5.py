"""US7869136B2/example-5: zoom lens, 17 elements, 4.68 to 92.7 mm, f/2.85 to 5.24. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d23, d27
    1: (4.68, 2.85, 39.295, 1.0, 25.73, 1.59, 4.67),
    2: (19.82, 4.43, None, 18.94, 8.18, 15.44, 7.78),
    3: (92.7, 5.24, None, 40.45, 2.3, 28.63, 1.24),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (0.0, -7.04083e-05, -1.82904e-06, 9.77667e-08, -1.69705e-09, 0.0),
    16: (0.0, -8.77784e-05, -1.01116e-06, 5.6418e-08, -2.23368e-09, 3.59187e-11),
    22: (0.0, -2.17277e-04, 5.36299e-06, -5.28517e-07, 1.1033e-08, -1.3725e-10),
    23: (0.0, -1.09771e-04, 5.91402e-06, -5.0913e-07, 8.38419e-09, -4.36735e-11),
    28: (0.0, 6.47128e-04, -4.20407e-05, -9.0415e-07, 1.15427e-08, 0.0),
    29: (0.0, 1.1205e-03, -5.77871e-05, -1.84279e-06, 5.68107e-08, 0.0),
}  # fmt: skip


def rows(d6, d14, d23, d27):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (59.292, 3.9, (1.497, 81.54)),  # 1
        (2289.832, 0.1, None),
        (45.6, 0.99, (1.84666, 23.78)),
        (24.423, 0.79, (1.7, 17)),
        (27.713, 4.57, (1.691, 54.82)),  # 5
        (138.214, d6, None),
        (170.683, 1.1, (1.883, 40.76)),
        (8.53, 4.79, None),
        (-46.254, 0.8, (1.883, 40.76)),
        (12.396, 0.01, (1.514, 42.83)),  # 10
        (12.396, 4.87, (1.78472, 25.68)),
        (-12.684, 1.15, None),
        (-11.499, 0.8, (1.7725, 49.6)),
        (-137.938, d14, None),
        (0.0, 1.3, None),  # 15: stop
        (10.743, 4.93, (1.58913, 61.14)),
        (-78.051, 0.1, None),
        (28.041, 2.77, (1.84666, 23.78)),
        (10.412, 1.42, None),
        (13.217, 3.12, (1.497, 81.54)),  # 20
        (-36.985, 0.64, None),
        (82.67, 1.36, (1.53071, 55.69)),
        (45.251, d23, None),
        (19.13, 2.68, (1.497, 81.54)),
        (-119.09, 0.01, (1.514, 42.83)),  # 25
        (-119.09, 0.82, (1.804, 46.57)),
        (76.031, d27, None),
        (147.374, 1.63, (1.53071, 55.69)),
        (-67.939, 1.09, None),
        (0.0, 4.0, (1.5168, 64.2)),  # 30
        (0.0, 0.97, None),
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
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
