"""US8243183B2/example-11: zoom lens, 11 elements, 5.14 to 24.48 mm, f/4 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d7, d12, d13, d21, d23
    1: (5.14, 4.0, 41.415, 1.05, 8.36, 8.95, 2.51, 2.89),
    2: (10.89, 5.23, None, 5.58, 3.83, 5.98, 4.99, 3.38),
    3: (24.48, 6.0, None, 8.61, 0.8, 0.8, 9.93, 3.62),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 2.32602e-06, -2.0741e-06, 5.13596e-08, -2.01584e-09),
    6: (0.0, 1.43481e-04, -2.32589e-06, 5.78628e-08, -1.86857e-09),
    8: (0.0, 2.67289e-04, -1.98193e-05, 1.04623e-06, -3.57176e-08),
    9: (0.0, -1.55209e-05, -2.85525e-06, 3.17794e-10, -3.128e-08),
    14: (0.0, -5.8924e-04, 5.7015e-07, -2.5346e-07, -3.95298e-10),
    15: (0.0, 3.80044e-04, -4.63412e-07, -1.046e-07, 0.0),
    22: (0.0, 9.79349e-05, 1.18e-05, -3.62585e-06, 1.18273e-07),
    23: (0.0, 2.5896e-04, -4.95846e-06, -3.22466e-06, 1.14024e-07),
}  # fmt: skip


def rows(d7, d12, d13, d21, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (48.577, 0.7, (2.00069, 25.46)),  # 1
        (10.107, 2.63, None),
        (0.0, 8.2, (1.84666, 23.78)),
        (0.0, 0.2, None),
        (17.629, 2.7, (1.6935, 53.21)),  # 5
        (-12.7, -0.5, None),
        (0.0, d7, None),
        (-12.6, 0.7, (1.7432, 49.34)),
        (25.775, 0.66, None),
        (-31.996, 1.77, (1.92286, 20.88)),  # 10
        (-8.701, 0.51, (1.883, 40.76)),
        (3895.339, d12, None),
        (0.0, d13, None),  # 13: stop
        (6.818, 2.96, (1.4965, 81.61)),
        (-10.365, 0.2, None),  # 15
        (14.0, 3.12, (1.497, 81.54)),
        (-12.304, 0.51, (1.58144, 40.75)),
        (165.043, 0.59, None),
        (35.016, 0.5, (1.90366, 31.32)),
        (4.196, 1.99, (1.48749, 70.23)),  # 20
        (5.597, d21, None),
        (15.787, 2.14, (1.53071, 55.6)),
        (-26.494, d23, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),  # 25
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
