"""US7885013B2/example-2: zoom lens, 9 elements, 5.09 to 49.13 mm, f/3.22 to 6. RayOptics 0.9.12.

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
    1: (5.09, 3.22, 40.58, 0.18, 15.93, 2.63, 4.02),
    2: (8.86, 4.13, 23.565, 3.38, 11.89, 7.72, 3.52),
    3: (15.82, 4.89, 13.455, 8.35, 8.46, 11.35, 3.76),
    4: (28.26, 5.54, 7.705, 12.85, 5.56, 14.54, 3.52),
    5: (49.13, 6.0, 4.495, 16.11, 1.74, 16.42, 3.19),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 7.60141e-06, -6.14494e-10, -1.66413e-10, 9.968e-13),
    4: (9.661, -6.41121e-05, -3.7513e-07, 3.89598e-08, -3.76958e-10),
    5: (0.42, -2.06875e-05, 4.78893e-06, -5.64122e-07, 1.10339e-08),
    8: (-1.493, -3.76904e-04, 7.91618e-07, 1.71181e-08, -5.12772e-09),
    10: (0.971, -1.16819e-03, -2.45336e-05, -3.08002e-06, 2.76241e-08),
    11: (-4.177, 6.64728e-04, 3.58772e-05, -4.27344e-06, 6.89037e-07),
    15: (0.0, 4.94926e-05, -3.22056e-06, 0.0, 0.0),
    16: (0.0, 1.33322e-04, -5.96091e-06, 5.14652e-08, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.75, 0.8, (2.10225, 16.79)),  # 1
        (19.118, 3.62, (1.76802, 49.24)),
        (-178.118, d3, None),
        (-285.349, 0.8, (1.83481, 42.71)),
        (6.941, 2.47, None),  # 5
        (-267.977, 1.78, (2.10225, 16.79)),
        (-18.223, 0.8, (1.83481, 42.71)),
        (40.283, d8, None),
        (0.0, 0.3, None),  # 9: stop
        (5.411, 2.57, (1.6935, 53.21)),  # 10
        (-22.837, 0.02, None),
        (5.448, 1.46, (1.497, 81.54)),
        (34.274, 0.62, (2.0033, 28.27)),
        (3.582, d14, None),
        (36.56, 3.31, (1.76802, 49.24)),  # 15
        (-14.197, d16, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
