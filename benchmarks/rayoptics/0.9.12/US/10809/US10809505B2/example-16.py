"""US10809505B2/example-16: zoom lens, 9 elements, 3.43 to 12.01 mm, f/3.19 to 5.48. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14, d16
    1: (3.43, 3.19, 65.195, 25.67, 2.4, 3.8, 1.11),
    2: (6.42, 3.95, None, 9.55, 5.2, 4.96, 1.86),
    3: (12.01, 5.48, None, 1.5, 12.18, 6.43, 0.8),
}

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, -3.72931e-05, 1.89572e-07),
    4: (-1.566, 0.0, 0.0),
    5: (0.0, 1.46434e-04, -1.20274e-06),
    6: (0.0, 7.19595e-05, -1.04935e-06),
    8: (0.0, -3.72e-05, 5.60586e-08),
    9: (0.0, 1.42419e-04, 1.69752e-06),
    13: (0.0, -1.31085e-03, 2.14798e-05),
    14: (0.0, -1.21073e-03, 1.32961e-05),
    15: (0.0, 8.70903e-04, -1.54606e-05),
    16: (0.0, 1.33279e-03, -1.88046e-05),
}  # fmt: skip


def rows(d6, d12, d14, d16):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (160.355, 1.4, (1.72916, 54.68)),  # 1
        (10.0, 5.72, None),
        (-53.459, 1.6, (1.53071, 55.69)),
        (9.207, 3.28, None),
        (44.236, 2.65, (1.63493, 23.89)),  # 5
        (-41.893, d6, None),
        (0.0, 0.5, None),  # 7: stop
        (9.684, 5.62, (1.8061, 40.92)),
        (45.95, 0.72, None),
        (17.157, 0.85, (1.84666, 23.78)),  # 10
        (5.901, 2.06, (1.497, 81.61)),
        (-24.526, d12, None),
        (12.586, 0.85, (1.53071, 55.69)),
        (6.865, d14, None),
        (114.926, 2.1, (1.53071, 55.69)),  # 15
        (-10.821, d16, None),
        (60.571, 1.01, (1.53071, 55.69)),
        (-141.171, 0.8, None),
        (0.0, 1.3, (1.51633, 64.14)),
        (0.0, 0.51, None),  # 20
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.53, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
