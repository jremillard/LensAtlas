"""US7656590B2/example-2: zoom lens, 7 elements, 7.78 to 22.42 mm, f/2.88 to 5.51. RayOptics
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
STOP = 4

POSITIONS = {  # focal length, F-number, half field, d3, d9, d11, d13
    1: (7.78, 2.88, 31.67, 14.57, 1.58, 2.21, 3.83),
    2: (10.35, 3.44, 24.04, 10.9, 4.35, 2.93, 3.0),
    3: (13.4, 4.0, 18.76, 7.6, 7.94, 2.24, 2.55),
    4: (18.0, 4.84, 14.105, 4.66, 10.8, 3.3, 2.09),
    5: (22.42, 5.51, 11.44, 2.38, 14.07, 3.27, 2.39),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (2.777, 4.38487e-04, 1.16381e-05, -3.29372e-07, 4.18427e-09),
    2: (-3.418, 5.12543e-04, -3.82583e-06, 0.0, 0.0),
    3: (26.883, 1.65598e-04, 1.414e-05, -3.80117e-07, 3.81175e-09),
    5: (0.348, -8.05884e-04, -5.80311e-05, 2.1895e-06, 0.0),
    6: (0.0, 6.47271e-04, -5.81071e-05, 7.29418e-06, -3.29262e-08),
    11: (0.0, 1.33935e-04, -1.96248e-05, 4.60497e-07, -6.31473e-09),
    13: (-0.391, 2.5905e-04, 2.68519e-06, 6.96644e-08, -4.04915e-10),
}  # fmt: skip


def rows(d3, d9, d11, d13):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-14.217, 0.7, (1.58313, 59.38)),  # 1
        (24.136, 0.65, (1.63494, 23.22)),
        (72.792, d3, None),
        (0.0, 0.0, None),  # 4: stop
        (4.961, 1.54, (1.8208, 42.71)),  # 5
        (-89.208, 0.15, None),
        (11.451, 1.0, (1.883, 40.76)),
        (142.631, 0.51, (1.80518, 25.42)),
        (3.372, d9, None),
        (29.312, 0.8, (1.52542, 55.78)),  # 10
        (21.393, d11, None),
        (49.315, 2.47, (1.52542, 55.78)),
        (-8.54, d13, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 13, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[12:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
