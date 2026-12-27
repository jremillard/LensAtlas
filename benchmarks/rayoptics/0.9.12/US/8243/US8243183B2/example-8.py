"""US8243183B2/example-8: zoom lens, 11 elements, 5.07 to 23.87 mm, f/3.48 to 4.89. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d11, d12, d20, d22
    1: (5.07, 3.48, 40.02, 1.02, 8.1, 8.05, 2.79, 2.85),
    2: (11.7, 4.75, None, 6.65, 2.47, 5.13, 6.46, 2.1),
    3: (23.87, 4.89, None, 9.02, 0.1, 0.2, 11.29, 2.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (1.809, -7.8268e-05, -4.83356e-08, 1.88799e-08, -1.01721e-09),
    6: (-0.021, 5.5014e-05, -2.67889e-07, 3.87895e-08, -1.19515e-09),
    7: (1.122, -2.30591e-04, 1.51962e-05, 2.20702e-07, -3.04578e-08),
    8: (-21.804, -3.2433e-04, 1.24274e-05, 8.96529e-07, -6.84697e-08),
    13: (-0.167, -2.10811e-04, 4.64654e-06, 3.202e-07, 0.0),
    14: (-0.083, 5.20986e-04, 1.92229e-06, 5.56624e-07, 0.0),
}  # fmt: skip


def rows(d6, d11, d12, d20, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (32.144, 0.6, (2.00069, 25.46)),  # 1
        (8.211, 2.83, None),
        (0.0, 8.2, (1.84666, 23.78)),
        (0.0, 0.2, None),
        (19.926, 2.66, (1.6779, 55.34)),  # 5
        (-12.034, d6, None),
        (-13.618, 0.48, (1.83481, 42.71)),
        (28.649, 0.67, None),
        (972.267, 1.4, (1.92286, 20.88)),
        (-10.789, 0.49, (1.883, 40.76)),  # 10
        (75.186, d11, None),
        (0.0, d12, None),  # 12: stop
        (7.206, 3.1, (1.51633, 64.14)),
        (-16.812, 0.1, None),
        (11.024, 2.8, (1.497, 81.54)),  # 15
        (-7.261, 0.5, (1.7859, 44.2)),
        (-11.533, 0.1, None),
        (16.351, 2.1, (1.801, 34.97)),
        (-6.815, 0.48, (2.0033, 28.27)),
        (4.383, d20, None),  # 20
        (-45.324, 1.66, (1.51633, 64.14)),
        (-9.64, d22, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 25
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
