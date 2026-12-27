"""US9088724B2/example-4: zoom lens, 10 elements, 4.55 to 87.43 mm, f/2.8 to 6.61. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d16, d18, d20
    1: (4.55, 2.8, 40.885, 0.45, 20.11, 2.0, 2.86, 3.98),
    2: (20.95, 4.97, None, 15.3, 6.95, 4.49, 11.78, 1.88),
    3: (87.43, 6.61, None, 30.32, 0.54, 5.73, 17.0, 1.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.10454e-06, -4.39811e-08, -3.52996e-10, 0.0),
    2: (0.0, -1.19227e-05, -5.88991e-09, -5.42899e-10, 0.0),
    3: (0.0, -2.33415e-05, 2.00844e-08, -2.04114e-10, 0.0),
    4: (0.0, -6.95768e-07, -2.14934e-08, -3.00803e-11, 0.0),
    7: (0.0, 1.34479e-04, 3.2804e-06, -7.12919e-08, 0.0),
    12: (0.0, -3.37024e-04, 9.95054e-06, -1.33615e-06, 5.24597e-08),
    13: (0.0, 2.53182e-04, 1.40851e-05, -1.72563e-06, 7.58e-08),
    20: (0.0, 4.46336e-04, 1.52757e-05, -1.30553e-06, 2.48676e-08),
}  # fmt: skip


def rows(d4, d10, d16, d18, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (36.63, 0.8, (1.63493, 23.9)),  # 1
        (20.718, 0.1, None),
        (19.512, 4.24, (1.5311, 55.91)),
        (-74.795, d4, None),
        (-85.585, 0.4, (2.001, 29.13)),  # 5
        (7.876, 2.59, None),
        (-9.437, 0.45, (1.5311, 55.91)),
        (20.186, 0.16, None),
        (19.51, 1.62, (1.94595, 17.98)),
        (-36.109, d10, None),  # 10
        (0.0, 0.66, None),  # 11: stop
        (6.526, 2.08, (1.58313, 59.38)),
        (-32.693, 1.32, None),
        (12.419, 0.43, (1.90366, 31.32)),
        (4.456, 3.06, (1.48749, 70.23)),  # 15
        (-20.011, d16, None),
        (48.103, 0.4, (1.5311, 55.91)),
        (5.768, d18, None),
        (106.839, 2.06, (1.5311, 55.91)),
        (-9.631, d20, None),  # 20
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.4, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.53, None),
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
