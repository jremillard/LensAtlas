"""US11803042B2/example-2: zoom lens, 13 elements, 24.72 to 101.85 mm, f/4.12 to 7.31. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d2, d8, d23, d25
    1: (24.72, 4.12, 38.84, 1.14, 24.14, 1.99, 13.79),
    2: (65.64, 6.62, 18.24, 19.7, 3.71, 0.8, 39.87),
    3: (101.85, 7.31, 11.99, 36.48, 0.7, 20.01, 34.68),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.0, -9.99795e-05, 1.19077e-06, -9.43895e-09, 5.5372e-11, -1.53779e-13),
    23: (0.0, -9.15748e-05, 9.17303e-07, -6.57008e-09, 3.24525e-11, -7.51436e-14),
}  # fmt: skip


def rows(d2, d8, d23, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (56.951, 6.4, (1.6516, 58.5)),  # 1
        (344.918, d2, None),
        (120.744, 1.2, (2.0033, 28.3)),
        (16.234, 7.81, None),
        (-106.253, 1.0, (1.6727, 32.1)),  # 5
        (33.492, 0.17, None),
        (26.188, 4.9, (1.95906, 17.5)),
        (182.623, d8, None),
        (28.669, 2.3, (1.963, 24.1)),
        (278.043, 0.82, None),  # 10
        (14.524, 4.5, (1.58913, 61.1)),
        (-50.234, 0.7, (1.78472, 25.7)),
        (12.756, 3.21, None),
        (0.0, 2.26, None),  # 14: stop
        (20.693, 0.7, (1.8515, 40.8)),  # 15
        (12.2, 4.0, (1.57135, 53)),
        (-53.732, 0.8, None),
        (26.971, 1.9, (1.59282, 68.6)),
        (95.845, 2.5, None),
        (58.488, 0.7, (2.00069, 25.5)),  # 20
        (18.686, 11.48, None),
        (-125.824, 2.0, (1.51823, 58.9)),
        (-800.0, d23, None),
        (68.787, 3.6, (1.95906, 17.5)),
        (1034.722, d25, None),  # 25
        (0.0, 1.5, (1.51633, 64.1)),
        (0.0, 1.12, None),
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
