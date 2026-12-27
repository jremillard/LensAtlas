"""US8164674B2/example-8: zoom lens, 9 elements, 5.052 to 48.618 mm, f/3.46 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d8, d14, d16, d20
    1: (5.05222, 3.45733, 40.355, 0.3, 15.54135, 3.12752, 2.99646, 0.38762),
    2: (15.64959, 5.46433, None, 8.95746, 7.00824, 11.76251, 2.58029, 0.40968),
    3: (48.61822, 6.0, None, 20.8311, 1.14616, 13.77409, 1.67884, 0.41724),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.1816, 2.4275e-05, 1.5552e-07, -1.2323e-09, -5.5582e-14, -1.5183e-14),
    3: (0.0, 8.1025e-06, 5.073e-09, -2.1711e-13, -9.2625e-13, 0.0),
    4: (0.0, -9.5505e-05, 3.1085e-06, -5.6103e-08, -4.154e-12, 4.9459e-12),
    5: (0.0, -1.143e-05, 4.6127e-06, 3.1134e-07, 9.1662e-09, -9.5412e-10),
    8: (0.0, -2.9611e-04, -4.9393e-06, -2.1103e-07, 1.0337e-08, -8.2485e-11),
    10: (0.0, -4.1069e-04, -4.3482e-06, 1.2134e-05, -2.2848e-06, 1.8506e-07),
    11: (0.0, 8.8913e-04, 5.0547e-05, 3.0961e-06, -1.0022e-07, 5.9925e-08),
    15: (0.0, -3.7979e-04, 8.7055e-06, 0.0, 0.0, 0.0),
    16: (0.0, -4.0106e-04, 1.1291e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (25.6405, 4.2, (1.58913, 61.14)),  # 1
        (-31.4271, 0.1, (1.63419, 23.39)),
        (-121.4819, d3, None),
        (466.277, 0.8, (1.85135, 40.1)),
        (6.2001, 3.194, None),  # 5
        (-144.1358, 1.7176, (1.94595, 17.98)),
        (-13.9448, 0.7, (1.7432, 49.34)),
        (135.0549, d8, None),
        (0.0, 0.0, None),  # 9: stop
        (4.8621, 2.6443, (1.59201, 67.02)),  # 10
        (-21.2524, 0.101, None),
        (7.3526, 1.7622, (1.497, 81.54)),
        (-6.1516, 0.4187, (1.62004, 36.26)),
        (3.4116, d14, None),
        (35.3139, 4.0519, (1.52542, 55.78)),  # 15
        (-9.9116, d16, None),
        (0.0, 0.4, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, d20, None),  # 20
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
