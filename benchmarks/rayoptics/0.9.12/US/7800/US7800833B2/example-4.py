"""US7800833B2/example-4: zoom lens, 9 elements, 5.11 to 48.99 mm, f/3.24 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d8, d14, d16
    1: (5.11, 3.24, 40.225, 0.18, 16.03, 2.96, 3.93),
    2: (15.78, 4.95, None, 8.37, 8.55, 11.63, 3.73),
    3: (48.99, 6.0, None, 16.2, 1.74, 16.63, 3.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.25893e-05, 5.29224e-09, -2.09551e-10, 7.93834e-13),
    4: (7.869, 6.69751e-05, -2.58449e-06, 6.22145e-08, -5.23773e-10),
    5: (0.227, 1.07973e-04, 6.32093e-06, -5.41685e-07, 1.70854e-08),
    8: (-1.493, -3.10021e-04, 5.60758e-07, -8.83358e-08, -2.21573e-09),
    10: (0.822, -1.11343e-03, -3.05892e-05, -1.85139e-06, -1.78845e-08),
    11: (-2.814, 4.08676e-04, -1.21638e-06, -7.04762e-07, 1.50032e-07),
    15: (0.0, 4.74683e-05, -7.77189e-07, 0.0, 0.0),
    16: (0.0, 1.67236e-04, -5.05549e-06, 6.48089e-08, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (20.015, 0.8, (2.0017, 20.64)),  # 1
        (16.318, 3.62, (1.59201, 67.02)),
        (-95.128, d3, None),
        (-72.309, 0.8, (1.83481, 42.71)),
        (7.089, 2.58, None),  # 5
        (-222.779, 1.64, (2.10225, 16.79)),
        (-18.442, 0.8, (1.83481, 42.71)),
        (56.401, d8, None),
        (0.0, 0.3, None),  # 9: stop
        (5.596, 2.49, (1.6935, 53.21)),  # 10
        (-19.119, 0.08, None),
        (5.586, 1.46, (1.497, 81.54)),
        (38.7, 0.71, (2.0033, 28.27)),
        (3.565, d14, None),
        (33.33, 3.0, (1.7433, 49.33)),  # 15
        (-14.041, d16, None),
        (0.0, 0.4, (1.54771, 62.84)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),  # 20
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
