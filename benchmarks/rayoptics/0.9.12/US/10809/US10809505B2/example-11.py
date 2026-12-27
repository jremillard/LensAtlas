"""US10809505B2/example-11: zoom lens, 8 elements, 3.75 to 11.25 mm, f/2.86 to 4.4. RayOptics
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
    1: (3.75, 2.86, 55.8, 25.85, 2.4, 3.8),
    2: (6.5, 3.48, None, 12.73, 3.46, 5.24),
    3: (11.25, 4.4, None, 4.33, 5.66, 6.3),
}

ASPHERES = {  # surface: K, A4, A6
    8: (0.0, 4.01494e-06, 6.73338e-06),
    9: (0.0, 8.60759e-04, 1.07426e-05),
    13: (0.0, 4.17582e-04, -1.79774e-05),
    14: (0.0, 6.37043e-04, 4.44571e-06),
    15: (0.0, -1.19565e-03, 5.07009e-05),
    16: (0.0, -4.2756e-05, 3.1771e-05),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (22.749, 1.2, (1.883, 40.76)),  # 1
        (9.39, 6.66, None),
        (-118.406, 1.0, (1.72916, 54.68)),
        (11.522, 2.0, None),
        (12.335, 3.0, (1.92286, 18.9)),  # 5
        (18.475, d6, None),
        (0.0, 0.5, None),  # 7: stop
        (7.32, 2.79, (1.7432, 49.34)),
        (-102.916, 0.55, None),
        (78.483, 0.8, (1.90366, 31.32)),  # 10
        (6.581, 2.17, (1.497, 81.61)),
        (-7.702, d12, None),
        (224.796, 0.8, (1.53071, 55.69)),
        (5.4, d14, None),
        (-19.781, 2.12, (1.53071, 55.69)),  # 15
        (-6.359, 1.5, None),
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
