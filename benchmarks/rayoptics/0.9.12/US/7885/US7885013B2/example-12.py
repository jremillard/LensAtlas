"""US7885013B2/example-12: zoom lens, 9 elements, 5.1 to 49.31 mm, f/3.25 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d8, d11, d14, d16
    1: (5.1, 3.25, 40.24, 0.18, 16.0, 0.04, 2.84, 4.14),
    2: (8.74, 4.1, 23.815, 3.38, 11.81, 0.16, 7.46, 3.62),
    3: (15.79, 4.89, 13.48, 8.19, 8.28, 0.26, 11.29, 3.63),
    4: (28.13, 5.55, 7.735, 12.78, 5.55, 0.25, 14.52, 3.45),
    5: (49.31, 6.0, 4.475, 16.12, 1.8, 0.27, 16.42, 3.19),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 7.40763e-06, -4.51297e-09, -1.21322e-10, 8.60726e-13),
    4: (9.661, -9.35774e-05, 1.71199e-06, 2.91403e-09, -1.86109e-10),
    5: (0.42, -2.83857e-05, 4.80878e-06, -5.87642e-07, 1.5266e-08),
    8: (-1.493, -3.6928e-04, 2.246e-06, 1.60947e-08, -6.38051e-09),
    10: (1.063, -1.24122e-03, -3.06956e-05, -3.12274e-06, -4.08825e-08),
    11: (-4.382, 6.02183e-04, 2.88488e-05, -4.06429e-06, 6.22236e-07),
    15: (0.0, 7.41118e-05, -2.05696e-06, 0.0, 0.0),
    16: (0.0, 1.27914e-04, -3.62263e-06, 2.93175e-08, 0.0),
}  # fmt: skip


def rows(d3, d8, d11, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.764, 0.8, (2.10225, 16.79)),  # 1
        (19.124, 3.62, (1.76802, 49.24)),
        (-179.186, d3, None),
        (-285.754, 0.8, (1.83481, 42.71)),
        (7.075, 2.43, None),  # 5
        (-181.865, 1.66, (2.10225, 16.79)),
        (-18.046, 0.8, (1.83481, 42.71)),
        (37.195, d8, None),
        (0.0, 0.3, None),  # 9: stop
        (5.451, 2.54, (1.6935, 53.21)),  # 10
        (-22.369, d11, None),
        (5.367, 1.46, (1.497, 81.54)),
        (44.307, 0.59, (2.0033, 28.27)),
        (3.586, d14, None),
        (27.914, 3.24, (1.76802, 49.24)),  # 15
        (-15.386, d16, None),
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
