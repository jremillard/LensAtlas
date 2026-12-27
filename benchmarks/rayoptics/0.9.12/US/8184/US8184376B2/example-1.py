"""US8184376B2/example-1: zoom lens, 6 elements, 4.63 to 16.22 mm, f/2.87 to 6.01. RayOptics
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
    1: (4.63, 2.87, 39.935, 12.7, 2.5, 2.86),
    2: (7.32, 3.59, None, 6.97, 5.36, 2.7),
    3: (16.22, 6.01, None, 1.6, 14.4, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 8.63164e-04, -1.44594e-05, -1.79441e-07, 6.44702e-09),
    2: (0.604, 3.55946e-04, 8.82553e-06, -1.63344e-06, -4.0367e-08),
    6: (-2.032, 9.55124e-04, -3.47908e-05, -1.61349e-05, -2.39598e-06),
    7: (0.0, -1.90243e-04, 5.16487e-05, -3.86916e-05, 0.0),
    13: (-4.289, -3.77823e-04, 6.57896e-06, -1.39603e-07, 0.0),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-75.732, 0.8, (1.8061, 40.92)),  # 1
        (6.159, 2.19, None),
        (8.286, 1.26, (1.92286, 18.9)),
        (12.932, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (4.218, 1.58, (1.58313, 59.38)),
        (-11.614, 0.1, None),
        (6.02, 1.5, (1.92286, 18.9)),
        (2.854, d9, None),
        (-10.0, 0.8, (1.52542, 55.78)),  # 10
        (-12.633, 0.1, None),
        (1570.615, 1.68, (1.52542, 55.78)),
        (-7.877, d13, None),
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
    # From surface 13, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[12:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
