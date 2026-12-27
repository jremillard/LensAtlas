"""US10809505B2/example-4: zoom lens, 8 elements, 3.43 to 12.01 mm, f/2.02 to 3.32. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14
    1: (3.43, 2.02, 67.645, 22.16, 2.4, 3.8),
    2: (6.42, 2.5, None, 9.1, 5.59, 4.42),
    3: (12.01, 3.32, None, 1.66, 12.89, 3.8),
}

ASPHERES = {  # surface: K, A4, A6
    8: (0.0, -1.02723e-04, -9.19949e-08),
    9: (0.0, 2.76596e-04, -2.31887e-08),
    13: (0.0, -3.31698e-03, 9.95905e-05),
    14: (0.0, -4.38301e-03, 8.45256e-05),
    15: (0.0, 1.64846e-03, -2.56048e-05),
    16: (0.0, 2.87943e-03, -6.70306e-06),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (32.21, 1.2, (1.883, 40.76)),  # 1
        (9.749, 6.76, None),
        (-27.638, 1.0, (1.72916, 54.68)),
        (12.398, 2.0, None),
        (16.137, 3.0, (1.92286, 18.9)),  # 5
        (41.45, d6, None),
        (0.0, 0.5, None),  # 7: stop
        (8.128, 3.56, (1.7432, 49.34)),
        (-69.1, 0.63, None),
        (32.311, 0.8, (1.90366, 31.32)),  # 10
        (5.463, 3.62, (1.497, 81.61)),
        (-12.006, d12, None),
        (10.924, 0.8, (1.53071, 55.69)),
        (5.518, d14, None),
        (9.201, 1.39, (1.53071, 55.69)),  # 15
        (39.826, 1.5, None),
        (0.0, 1.3, (1.51633, 64.14)),
        (0.0, 0.51, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.53, None),  # 20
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
