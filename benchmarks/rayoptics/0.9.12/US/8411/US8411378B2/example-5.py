"""US8411378B2/example-5: zoom lens, 10 elements, 6.06 to 23.5 mm, f/1.85 to 3.64. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17
    1: (6.06, 1.85, 39.345, 30.79, 4.96, 3.92),
    2: (8.49, 2.03, None, 18.2, 6.91, 4.79),
    3: (11.9, 2.32, None, 9.73, 10.69, 5.57),
    4: (16.69, 2.69, None, 3.26, 16.07, 7.17),
    5: (23.5, 3.64, None, 2.01, 28.97, 3.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.898, 4.94412e-05, 5.12783e-08, -3.52831e-09, -2.6388e-12),
    8: (-0.869, 1.24216e-05, 1.18371e-06, 0.0, 0.0),
    9: (0.0, 4.55665e-05, 1.32355e-06, 0.0, 0.0),
    15: (0.0, 2.41865e-05, -8.36542e-07, 0.0, 0.0),
    18: (0.0, -1.81199e-04, 2.47633e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.308, 1.3, (1.58313, 59.38)),  # 1
        (12.456, 4.68, None),
        (-73.175, 1.2, (1.816, 46.62)),
        (12.817, 2.87, None),
        (19.872, 2.63, (2.00069, 25.46)),  # 5
        (70.108, d6, None),
        (0.0, 0.34, None),  # 7: stop
        (15.669, 1.99, (1.7432, 49.34)),
        (336.46, 0.1, None),
        (8.306, 2.54, (1.734, 51.47)),  # 10
        (16.309, 0.8, (1.76182, 26.52)),
        (6.314, 2.02, None),
        (-100.0, 0.7, (1.69895, 30.13)),
        (19.39, 2.5, (1.51633, 64.14)),
        (-14.108, d15, None),  # 15
        (18.851, 2.7, (1.48749, 70.23)),
        (-36.406, d17, None),
        (-38.875, 1.0, (1.58313, 59.38)),
        (0.0, 1.0, None),
        (0.0, 0.5, (1.54771, 62.84)),  # 20
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
