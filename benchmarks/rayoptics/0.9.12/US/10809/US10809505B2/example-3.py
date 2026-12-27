"""US10809505B2/example-3: zoom lens, 8 elements, 3.43 to 12 mm, f/2.03 to 3.43. RayOptics 0.9.12.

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
    1: (3.43, 2.03, 65.51, 24.44, 2.4, 3.8),
    2: (6.42, 2.6, None, 10.56, 4.04, 6.65),
    3: (12.0, 3.43, None, 1.5, 11.28, 5.47),
}

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 1.21078e-04, -1.49989e-06),
    4: (-1.505, 3.64113e-04, -4.31785e-06),
    5: (0.0, 1.44294e-04, -2.58598e-06),
    6: (0.0, 1.44117e-05, -1.92182e-06),
    8: (0.0, -7.74716e-05, -1.84248e-07),
    9: (0.0, 1.84935e-04, 1.05261e-07),
    13: (0.0, -5.44665e-04, 2.08158e-05),
    14: (0.0, -3.75204e-04, 1.15393e-05),
    15: (0.0, 1.32007e-03, 2.07288e-05),
    16: (0.0, 2.10795e-03, 4.52739e-05),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (106.833, 1.4, (1.72916, 54.68)),  # 1
        (10.0, 5.71, None),
        (-37.476, 1.6, (1.53071, 55.69)),
        (8.7, 2.55, None),
        (25.907, 2.74, (1.63493, 23.89)),  # 5
        (-77.885, d6, None),
        (0.0, 0.5, None),  # 7: stop
        (7.666, 2.44, (1.854, 40.39)),
        (238.702, 0.98, None),
        (25.11, 0.85, (2.001, 29.13)),  # 10
        (4.842, 3.72, (1.497, 81.61)),
        (-13.399, d12, None),
        (459.996, 0.85, (1.53071, 55.69)),
        (13.913, d14, None),
        (12.918, 1.65, (1.53071, 55.69)),  # 15
        (-71.557, 1.5, None),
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
